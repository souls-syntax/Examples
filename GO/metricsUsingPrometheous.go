package metrics

import "github.com/prometheus/client_golang/prometheus"

var (
	// VerifyRequestTotal counts all incoming verify requests.
	VerifyRequestTotal = prometheus.NewCounter(prometheus.CounterOpts{
		Name: "template_verify_requests_total",
		Help: "Total number of verify requests.",
	})

	// VerifyLatencyMs tracks verify request latency in milliseconds.
	VerifyLatencyMs = prometheus.NewHistogram(prometheus.HistogramOpts{
		Name:    "template_verify_latency_ms",
		Help:    "Latency of verify requests in milliseconds.",
		Buckets: []float64{5, 10, 25, 50, 100, 250, 500, 1000, 2500, 5000},
	})

	// RaceWinnerTotal counts which source won the db-vs-bert race, by "source" label.
	RaceWinnerTotal = prometheus.NewCounterVec(prometheus.CounterOpts{
		Name: "template_race_winner_total",
		Help: "Which source won the race (db vs bert).",
	}, []string{"source"})

	// CacheHitsTotal counts cache hits.
	CacheHitsTotal = prometheus.NewCounter(prometheus.CounterOpts{
		Name: "template_cache_hits_total",
		Help: "Total cache hits.",
	})

	// CacheMissTotal counts cache misses.
	CacheMissTotal = prometheus.NewCounter(prometheus.CounterOpts{
		Name: "template_cache_misses_total",
		Help: "Total cache misses.",
	})

	// AsyncJobsEnqueuedTotal counts async jobs successfully enqueued.
	AsyncJobsEnqueuedTotal = prometheus.NewCounter(prometheus.CounterOpts{
		Name: "template_async_jobs_enqueued_total",
		Help: "Total async jobs enqueued.",
	})

	// AsyncJobsDroppedTotal counts async jobs dropped (queue full or error).
	AsyncJobsDroppedTotal = prometheus.NewCounter(prometheus.CounterOpts{
		Name: "template_async_jobs_dropped_total",
		Help: "Total async jobs dropped.",
	})
)
