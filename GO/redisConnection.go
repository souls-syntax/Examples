package whatever

import (
	"context"
	"encoding/json"
	"time"

	"github.com/redis/go-redis/v9"
	"github.com/souls-syntax/Templates/internal/models"
)

// RedisCache wraps a Redis client for JSON-serialized CacheDecision storage.
type RedisCache struct {
	client *redis.Client
}

func NewRedisCache(client *redis.Client) *RedisCache {
	return &RedisCache{client: client}
}

// Get returns the cached decision for key.
// Returns false on miss, expiry, or any infra failure (fail-open).
func (r *RedisCache) Get(ctx context.Context, key string) (*models.CacheDecision, bool) {
	val, err := r.client.Get(ctx, key).Result()
	if err != nil {
		return nil, false
	}

	var res models.CacheDecision
	if err := json.Unmarshal([]byte(val), &res); err != nil {
		return nil, false
	}

	return &res, true
}

// Set serializes val as JSON and stores it under key with the given TTL.
func (r *RedisCache) Set(ctx context.Context, key string, val models.CacheDecision, ttl time.Duration) error {
	data, err := json.Marshal(val)
	if err != nil {
		return err
	}
	return r.client.Set(ctx, key, data, ttl).Err()
}
