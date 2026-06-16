package service

import (
	"context"
	"log"
	"time"

	"github.com/souls-syntax/Templates/internal/cache"
	"github.com/souls-syntax/Templates/internal/database"
	"github.com/souls-syntax/Templates/internal/metrics"
)

type AnalysisJob struct {
	Hash      string
	QueryText string
}

type AsyncProcessor struct {
	jobQueue chan AnalysisJob
	llm      *LlmClient
	db       *database.Store
	cache    *cache.RedisCache
}

// NewAsyncProcessor starts a background worker that processes LLM analysis jobs.
// Cancel ctx to shut it down gracefully.
func NewAsyncProcessor(ctx context.Context, llm *LlmClient, db *database.Store, c *cache.RedisCache) *AsyncProcessor {
	w := &AsyncProcessor{
		jobQueue: make(chan AnalysisJob, 10000),
		llm:      llm,
		db:       db,
		cache:    c,
	}
	go w.start(ctx)
	return w
}

func (w *AsyncProcessor) start(ctx context.Context) {
	log.Println("async processor: started")
	for {
		select {
		case <-ctx.Done():
			log.Println("async processor: shutting down")
			return
		case job := <-w.jobQueue:
			log.Printf("async processor: processing job %s", job.Hash[:8])

			decision, err := w.llm.GetAnalysis(ctx, job.QueryText)
			if err != nil {
				log.Printf("async processor: LLM failed for %s: %v", job.Hash, err)
				continue
			}

			decision.QueryText = job.QueryText
			decision.QueryHash = job.Hash

			if err := w.db.SaveDecision(decision, "LLM-ASYNC"); err != nil {
				log.Printf("async processor: failed to save decision for %s: %v", job.Hash, err)
			}

			if err := w.cache.Set(ctx, job.Hash, decision.ToCacheModel(), 2*time.Hour); err != nil {
				log.Printf("async processor: failed to cache decision for %s: %v", job.Hash, err)
			}

			log.Printf("async processor: completed %s verdict=%s confidence=%.2f", job.Hash, decision.Verdict, decision.Confidence)
		}
	}
}

// Enqueue submits a job for async LLM analysis. Drops silently if queue is full.
func (w *AsyncProcessor) Enqueue(hash, text string) {
	select {
	case w.jobQueue <- AnalysisJob{Hash: hash, QueryText: text}:
		metrics.AsyncJobsEnqueuedTotal.Inc()
	default:
		log.Printf("async processor: queue full, dropping job %s", hash)
		metrics.AsyncJobsDroppedTotal.Inc()
	}
}
