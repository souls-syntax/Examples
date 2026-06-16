package database

import (
	"database/sql"
	"errors"
	"log"
	"time"

	_ "github.com/lib/pq"
	"github.com/souls-syntax/Templates/internal/models"
)

// Store wraps a Postgres connection for decision persistence.
type Store struct {
	db *sql.DB
}

// NewStore opens and pings a Postgres connection. Returns error if unreachable.
func NewStore(connStr string) (*Store, error) {
	db, err := sql.Open("postgres", connStr)
	if err != nil {
		return nil, err
	}
	if err := db.Ping(); err != nil {
		return nil, err
	}
	return &Store{db: db}, nil
}

// Init creates the queries table if it doesn't exist.
func (s *Store) Init() error {
	_, err := s.db.Exec(`
		CREATE TABLE IF NOT EXISTS queries (
			hash               TEXT PRIMARY KEY,
			query_text         TEXT NOT NULL,
			verdict            TEXT,
			confidence         FLOAT,
			decider            TEXT,
			source             TEXT,
			created_at         TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
			verified_by_human  BOOLEAN DEFAULT FALSE,
			human_notes        TEXT,
			hit_count          INT DEFAULT 1
		);
	`)
	return err
}

// SaveDecision inserts a decision or updates verdict and confidence on hash conflict.
func (s *Store) SaveDecision(d models.Decision, source string) error {
	_, err := s.db.Exec(`
		INSERT INTO queries (hash, query_text, verdict, confidence, decider, source, created_at)
		VALUES ($1, $2, $3, $4, $5, $6, $7)
		ON CONFLICT (hash) DO UPDATE
		SET verdict = EXCLUDED.verdict, confidence = EXCLUDED.confidence;
	`, d.QueryHash, d.QueryText, d.Verdict, d.Confidence, d.Decider, source, time.Now())
	return err
}

// GetDecision fetches a decision by hash and increments its hit_count.
// Returns a not-found error if the hash doesn't exist.
func (s *Store) GetDecision(hash string) (models.Decision, error) {
	var d models.Decision
	err := s.db.QueryRow(
		`SELECT query_text, verdict, confidence, decider FROM queries WHERE hash = $1`, hash,
	).Scan(&d.QueryText, &d.Verdict, &d.Confidence, &d.Decider)
	if err != nil {
		if errors.Is(err, sql.ErrNoRows) {
			return models.Decision{}, errors.New("not found")
		}
		return models.Decision{}, err
	}

	if _, err := s.db.Exec(`UPDATE queries SET hit_count = hit_count + 1 WHERE hash = $1`, hash); err != nil {
		log.Printf("warn: failed to increment hit_count for hash %s: %v", hash, err)
	}

	return d, nil
}
