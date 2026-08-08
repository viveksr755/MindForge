from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Any
from uuid import uuid4

from jose import JWTError, jwt

from app.core.config import settings


class JWTService:
    """
    Handles creation and validation of JWT tokens.

    Access Tokens:
        - Stateless
        - Short lived

    Refresh Tokens:
        - Contain Session ID
        - Contain Token ID
        - Used with database-backed sessions
    """

    # ------------------------------------------------------------------
    # INTERNAL
    # ------------------------------------------------------------------

    def _create_token(
        self,
        *,
        user_id: str,
        token_type: str,
        expires_delta: timedelta,
        session_id: str | None = None,
    ) -> str:

        now = datetime.now(UTC)

        payload: dict[str, Any] = {
            "sub": str(user_id),
            "type": token_type,
            "iat": now,
            "exp": now + expires_delta,
        }

        if session_id is not None:
            payload["sid"] = str(session_id)
            payload["jti"] = str(uuid4())

        return jwt.encode(
            payload,
            settings.JWT_SECRET_KEY.get_secret_value(),
            algorithm=settings.JWT_ALGORITHM,
        )

    # ------------------------------------------------------------------
    # ACCESS TOKEN
    # ------------------------------------------------------------------

    def create_access_token(
        self,
        user_id: str,
    ) -> str:

        return self._create_token(
            user_id=user_id,
            token_type="access",
            expires_delta=timedelta(
                minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES,
            ),
        )

    # ------------------------------------------------------------------
    # REFRESH TOKEN
    # ------------------------------------------------------------------

    def create_refresh_token(
        self,
        *,
        user_id: str,
        session_id: str,
        remember_me: bool = False,
    ) -> str:

        days = (
            settings.REFRESH_TOKEN_REMEMBER_ME_DAYS
            if remember_me
            else settings.REFRESH_TOKEN_EXPIRE_DAYS
        )

        return self._create_token(
            user_id=user_id,
            token_type="refresh",
            expires_delta=timedelta(days=days),
            session_id=session_id,
        )

    # ------------------------------------------------------------------
    # VERIFY
    # ------------------------------------------------------------------

    def verify(
        self,
        token: str,
    ) -> dict[str, Any]:

        return jwt.decode(
            token,
            settings.JWT_SECRET_KEY.get_secret_value(),
            algorithms=[settings.JWT_ALGORITHM],
        )

    # ------------------------------------------------------------------
    # SAFE VERIFY
    # ------------------------------------------------------------------

    def verify_or_none(
        self,
        token: str,
    ) -> dict[str, Any] | None:

        try:
            return self.verify(token)
        except JWTError:
            return None

    # ------------------------------------------------------------------
    # PAYLOAD HELPERS
    # ------------------------------------------------------------------

    def get_payload(
        self,
        token: str,
    ) -> dict[str, Any]:

        return self.verify(token)

    def get_user_id(
        self,
        token: str,
    ) -> str:

        return self.verify(token)["sub"]

    def get_session_id(
        self,
        token: str,
    ) -> str | None:

        return self.verify(token).get("sid")

    def get_token_type(
        self,
        token: str,
    ) -> str:

        return self.verify(token)["type"]

    def is_access_token(
        self,
        token: str,
    ) -> bool:

        return self.get_token_type(token) == "access"

    def is_refresh_token(
        self,
        token: str,
    ) -> bool:

        return self.get_token_type(token) == "refresh"


jwt_service = JWTService()