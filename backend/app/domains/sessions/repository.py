from __future__ import annotations

from datetime import datetime
from typing import Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domains.sessions.models import UserSession


class UserSessionRepository:
    """
    Repository responsible for persistence of user sessions.
    """

    def __init__(self, db: Session):
        self.db = db

    # ------------------------------------------------------------------
    # CREATE
    # ------------------------------------------------------------------

    def create(self, session: UserSession) -> UserSession:
        self.db.add(session)
        self.db.flush()
        self.db.refresh(session)
        return session

    # ------------------------------------------------------------------
    # READ
    # ------------------------------------------------------------------

    def get_by_id(self, session_id) -> UserSession | None:
        stmt = (
            select(UserSession)
            .where(UserSession.id == session_id)
        )

        return self.db.scalar(stmt)

    def get_by_refresh_hash(
        self,
        refresh_hash: str,
    ) -> UserSession | None:

        stmt = (
            select(UserSession)
            .where(
                UserSession.refresh_token_hash == refresh_hash,
                UserSession.revoked_at.is_(None),
            )
        )

        return self.db.scalar(stmt)

    def get_active_sessions(
        self,
        user_id,
    ) -> Sequence[UserSession]:

        stmt = (
            select(UserSession)
            .where(
                UserSession.user_id == user_id,
                UserSession.revoked_at.is_(None),
            )
            .order_by(UserSession.created_at.desc())
        )

        return self.db.scalars(stmt).all()

    # ------------------------------------------------------------------
    # UPDATE
    # ------------------------------------------------------------------

    def rotate_refresh_token(
        self,
        session: UserSession,
        new_hash: str,
        expires_at: datetime,
    ) -> UserSession:

        session.refresh_token_hash = new_hash
        session.expires_at = expires_at
        session.last_used_at = datetime.utcnow()

        self.db.flush()

        return session

    def touch(
        self,
        session: UserSession,
    ) -> None:

        session.last_used_at = datetime.utcnow()

        self.db.flush()

    # ------------------------------------------------------------------
    # DELETE / REVOKE
    # ------------------------------------------------------------------

    def revoke(
        self,
        session: UserSession,
    ) -> None:

        session.revoked_at = datetime.utcnow()

        self.db.flush()

    def revoke_all(
        self,
        user_id,
    ) -> int:

        sessions = self.get_active_sessions(user_id)

        now = datetime.utcnow()

        for session in sessions:
            session.revoked_at = now

        self.db.flush()

        return len(sessions)

    def cleanup_expired(self) -> int:

        stmt = (
            select(UserSession)
            .where(
                UserSession.expires_at < datetime.utcnow()
            )
        )

        expired = self.db.scalars(stmt).all()

        for session in expired:
            self.db.delete(session)

        self.db.flush()

        return len(expired)


    def save(self) -> None:
        self.db.flush()