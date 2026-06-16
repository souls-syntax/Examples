-- +goose Up
CREATE TABLE refresh_tokens (token text PRIMARY KEY, created_at TIMESTAMP NOT NULL DEFAULT now(), updated_at   
TIMESTAMP NOT NULL DEFAULT now(), user_id UUID NOT NULL, expires_at TIMESTAMP NOT NULL, revoked_at TIMESTAMP 
DEFAULT NULL, CONSTRAINT fk_refresh_token_users_id FOREIGN KEY(user_id)
REFERENCES users(id) ON DELETE CASCADE);

-- +goose Down
DROP TABLE refresh_tokens;

