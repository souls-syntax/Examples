// Pattern: Token Refresh Handler

package handler

import (
	"net/http"
	"time"

	"github.com/<your-org>/<your-project>/internal/auth"
	"github.com/<your-org>/<your-project>/internal/utils"
)

func (cfg *ApiConfig) Refresh(w http.ResponseWriter, r *http.Request) {
	token, err := auth.GetBearerToken(r.Header)
	if err != nil {
		utils.RespondWithError(w, http.StatusUnauthorized, "missing token")
		return
	}

	rt, err := cfg.DB.GetRefreshTokenByUserID(r.Context(), token)
	if err != nil {
		utils.RespondWithError(w, http.StatusUnauthorized, "invalid token")
		return
	}

	if rt.RevokedAt.Valid || time.Now().After(rt.ExpiresAt) {
		utils.RespondWithError(w, http.StatusUnauthorized, "token expired or revoked")
		return
	}

	newJWT, err := auth.MakeJWT(rt.UserID, cfg.JWT, time.Hour)
	if err != nil {
		utils.RespondWithError(w, http.StatusInternalServerError, "failed to create token")
		return
	}

	utils.RespondWithJson(w, http.StatusOK, map[string]string{
		"token": newJWT,
	})
}
