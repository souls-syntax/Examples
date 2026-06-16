package handler

import (
	"encoding/json"
	"net/http"
	"time"

	"github.com/alexedwards/argon2id"
	"github.com/google/uuid"
	"github.com/<yourorg>/<yourproject>/internal/auth"
	"github.com/<yourorg>/<yourproject>/internal/database"
	"github.com/<yourorg>/<yourproject>/internal/utils"
)

type loginRequest struct {
	Email    string `json:"email"`
	Password string `json:"password"`
}

type loginResponse struct {
	ID           uuid.UUID `json:"id"`
	CreatedAt    time.Time `json:"created_at"`
	UpdatedAt    time.Time `json:"updated_at"`
	Email        string    `json:"email"`
	Token        string    `json:"token"`
	RefreshToken string    `json:"refresh_token"`
	ChirpyRed    bool      `json:"is_chirpy_red"`
}

func (cfg *ApiConfig) LogUser(w http.ResponseWriter, r *http.Request) {
	defer r.Body.Close()

	var body loginRequest
	if err := json.NewDecoder(r.Body).Decode(&body); err != nil {
		utils.RespondWithError(w, http.StatusBadRequest, "invalid request body")
		return
	}

	user, err := cfg.DB.GetUserByEmail(r.Context(), body.Email)
	if err != nil {
		utils.RespondWithError(w, http.StatusUnauthorized, "incorrect email or password")
		return
	}

	match, err := argon2id.ComparePasswordAndHash(body.Password, user.Password)
	if err != nil {
		utils.RespondWithError(w, http.StatusInternalServerError, "something went wrong")
		return
	}
	if !match {
		utils.RespondWithError(w, http.StatusUnauthorized, "incorrect email or password")
		return
	}

	token, err := auth.MakeJWT(user.ID, cfg.JWT, time.Hour)
	if err != nil {
		utils.RespondWithError(w, http.StatusInternalServerError, "failed to create token")
		return
	}

	refreshToken, err := auth.MakeRefreshToken()
	if err != nil {
		utils.RespondWithError(w, http.StatusInternalServerError, "failed to create refresh token")
		return
	}

	err = cfg.DB.StoreNewRefreshToken(r.Context(), database.StoreNewRefreshTokenParams{
		Token:     refreshToken,
		UserID:    user.ID,
		ExpiresAt: time.Now().Add(60 * 24 * time.Hour),
	})
	if err != nil {
		utils.RespondWithError(w, http.StatusInternalServerError, "failed to store refresh token")
		return
	}

	utils.RespondWithJson(w, http.StatusOK, loginResponse{
		ID:           user.ID,
		CreatedAt:    user.CreatedAt,
		UpdatedAt:    user.UpdatedAt,
		Email:        user.Email,
		Token:        token,
		RefreshToken: refreshToken,
		ChirpyRed:    user.IsChirpyRed,
	})
}
