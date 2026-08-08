from __future__ import annotations

import hashlib
from datetime import UTC, datetime, timedelta
from typing import Optional

from jose import JWTError
from uuid import UUID

from app.core.config import settings
from app.domains.auth.exceptions import InvalidCredentialsError
from app.domains.auth.jwt_service import jwt_service
from app.domains.sessions.models import UserSession
from app.domains.sessions.repository import UserSessionRepository
from app.domains.auth.exceptions import InvalidRefreshTokenError



class SessionManager:
    """
    Handles all refresh-token backed sessions.

    Responsibilities
    ----------------
    • Create login sessions
    • Validate refresh tokens
    • Rotate refresh tokens
    • Logout current session
    • Logout all sessions
    • Active session listing

    JWT creation/verification remains inside JWTService.

    Authentication business logic remains inside
    AuthenticationService.
    """

    def __init__(
        self,
        repository: UserSessionRepository,
    ) -> None:

        self.repository = repository

    # ==========================================================
    # Helpers
    # ==========================================================

    @staticmethod
    def hash_refresh_token(
        token: str,
    ) -> str:
        """
        Refresh tokens are never stored in plaintext.
        """

        return hashlib.sha256(
            token.encode("utf-8")
        ).hexdigest()

    @staticmethod
    def refresh_expiry(
        remember_me: bool,
    ) -> datetime:

        days = (
            settings.REFRESH_TOKEN_REMEMBER_ME_DAYS
            if remember_me
            else settings.REFRESH_TOKEN_EXPIRE_DAYS
        )

        return datetime.now(UTC) + timedelta(days=days)

    # ==========================================================
    # Session Creation
    # ==========================================================

    def create_session(
        self,
        *,
       user_id: UUID,
        remember_me: bool = False,
        device_name: Optional[str] = None,
        ip_address: Optional[str] = None,
        user_agent: Optional[str] = None,
    ) -> tuple[str, str]:

        """
        Creates a DB session
        Issues JWT pair
        Stores only hashed refresh token
        """

        session = UserSession(

            user_id=user_id,

            refresh_token_hash="",

            remember_me=remember_me,

            expires_at=self.refresh_expiry(
                remember_me
            ),

            device_name=device_name,

            ip_address=ip_address,

            user_agent=user_agent,
        )

        session = self.repository.create(session)

        access_token = jwt_service.create_access_token(
            user_id=str(user_id)
        )

        refresh_token = jwt_service.create_refresh_token(
            user_id=str(user_id),
            session_id=str(session.id),
            remember_me=remember_me,
        )

        session.refresh_token_hash = self.hash_refresh_token(
            refresh_token
        )

        session.last_used_at = datetime.now(UTC)
        self.repository.save()

        return (
            access_token,
            refresh_token,
        )

    # ==========================================================
    # Validation
    # ==========================================================

    def validate_refresh_token(
        self,
        refresh_token: str,
    ) -> UserSession:

        """
        Verifies JWT

        Finds DB session

        Checks:

            - exists
            - not revoked
            - not expired
            - hash matches
        """

        try:

            payload = jwt_service.verify(
                refresh_token
            )

        except JWTError as ex:
            raise InvalidRefreshTokenError() from ex

        if payload.get("type") != "refresh":
            raise InvalidRefreshTokenError()

        session_id = payload.get("sid")

        if session_id is None:
            raise InvalidRefreshTokenError()

        session = self.repository.get_by_id(
            session_id
        )

        if session is None:
            raise InvalidRefreshTokenError()

        if session.revoked_at is not None:
            raise InvalidRefreshTokenError()

        if session.expires_at <= datetime.now(UTC):
            raise InvalidRefreshTokenError()

        token_hash = self.hash_refresh_token(
            refresh_token
        )

        if token_hash != session.refresh_token_hash:
            raise InvalidRefreshTokenError()

        session.last_used_at = datetime.now(UTC)
        self.repository.save()

        return session

        # ==========================================================
    # Refresh Token Rotation
    # ==========================================================

    def rotate_refresh_token(
        self,
        session: UserSession,
    ) -> tuple[str, str]:
        """
        Rotates the refresh token.

        Old refresh token becomes invalid immediately.
        """

        access_token = jwt_service.create_access_token(
            user_id=str(session.user_id),
        )

        refresh_token = jwt_service.create_refresh_token(
            user_id=str(session.user_id),
            session_id=str(session.id),
            remember_me=session.remember_me,
        )

        session.refresh_token_hash = self.hash_refresh_token(
            refresh_token
        )

        session.last_used_at = datetime.now(UTC)
        self.repository.save()

        session.expires_at = self.refresh_expiry(
            session.remember_me
        )

        return (
            access_token,
            refresh_token,
        )

    # ==========================================================
    # Logout Current Session
    # ==========================================================

    def logout(
        self,
        refresh_token: str,
    ) -> None:
        """
        Revokes a single session.
        """

        session = self.validate_refresh_token(
            refresh_token
        )

        session.revoked_at = datetime.now(UTC)

    # ==========================================================
    # Logout All Sessions
    # ==========================================================

    def logout_all(
        self,
        user_id: UUID,
    ) -> int:
        """
        Revokes every active session belonging
        to the specified user.
        """

        sessions = self.repository.get_active_sessions(
            user_id
        )

        now = datetime.now(UTC)

        for session in sessions:
            session.revoked_at = now

        return len(sessions)

    # ==========================================================
    # Session Queries
    # ==========================================================

    def get_active_sessions(
        self,
        user_id: str,
    ) -> list[UserSession]:

        return list(
            self.repository.get_active_sessions(
                user_id
            )
        )

    def get_session(
        self,
        session_id,
    ) -> UserSession | None:

        return self.repository.get_by_id(
            session_id
        )

    # ==========================================================
    # Cleanup
    # ==========================================================

    def cleanup_expired_sessions(
        self,
    ) -> int:
        """
        Permanently removes expired sessions.

        Can be executed periodically by a scheduler.
        """

        return self.repository.cleanup_expired()

    # ==========================================================
    # Utility
    # ==========================================================

    def is_session_active(
        self,
        session: UserSession,
    ) -> bool:
        """
        Checks whether a session is active.
        """

        if session.revoked_at is not None:
            return False

        if session.expires_at <= datetime.now(UTC):
            return False

        return True