	// Trying the cache out
	cacheVal, hit := v.Cache.Get(ctx, hash)

	// Cache hit then
	if hit {
		metrics.CacheHitsTotal.Inc()
		//Create decision
		dec := models.Decision{
			QueryHash:  hash,
			QueryText:  queryText,
			Verdict:    cacheVal.Verdict,
			Confidence: cacheVal.Confidence,
			Decider:    cacheVal.Decider,
		}

		//Create observations
		obs := models.Observation{
			Source:           "Redis",
			ProcessingTimeMs: time.Since(start).Milliseconds(),
		}

		resp := BuildResponse(dec, obs)
		return resp, nil
	}
	metrics.CacheMissTotal.Inc()
	type raceResult struct {
		dec models.Decision
		src string
		err error
	}

	resultChan := make(chan raceResult, 2)

	go func() {
		dec, err := v.DB.GetDecision(hash)
		if err == nil {
			resultChan <- raceResult{dec: dec, src: "Postgres-History", err: nil}
		} else {
			resultChan <- raceResult{err: errors.New("db miss")}
		}
	}()

	go func() {
		dec, err := v.Bert.GetVerdict(ctx, queryText)
		if err == nil {
			dec.QueryHash = hash
			dec.QueryText = queryText
			resultChan <- raceResult{dec: dec, src: "BERT-Python", err: nil}
		} else {
			resultChan <- raceResult{err: err}
		}
	}()

	var finalDecision models.Decision
	var finalSource string

	// such big app first for loop
	for i := 0; i < 2; i++ {
		res := <-resultChan
		if res.err == nil {
			finalDecision = res.dec
			finalSource = res.src
			break
		}
	}

	if finalDecision.Verdict == "" {
		return models.VerifyResponse{}, errors.New("Intelligence failure")
	}

	if finalDecision.Verdict == "Postgres-History" {
		metrics.RaceWinnerTotal.WithLabelValues("db").Inc()
	} else {
		metrics.RaceWinnerTotal.WithLabelValues("bert").Inc()
	}

	obs := models.Observation{
		Source:           finalSource,
		ProcessingTimeMs: time.Since(start).Milliseconds(),
	}

