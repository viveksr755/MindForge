from __future__ import annotations

from datetime import (
    UTC,
    datetime,
    timedelta,
)
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domains.study.model import (
    StudySession,
    StudySessionStatus,
)


class StudyRepository:
    """
    Handles all persistence operations for StudySession.

    This class contains ONLY database operations.

    No business logic should exist here.
    """

    def __init__(
        self,
        db: Session,
    ) -> None:
        self.db = db

    # ==========================================================
    # CREATE
    # ==========================================================

    def create(
        self,
        session: StudySession,
    ) -> StudySession:

        self.db.add(session)
        self.db.flush()
        self.db.refresh(session)

        return session

    # ==========================================================
    # READ
    # ==========================================================

    def get_by_id(
        self,
        session_id: UUID,
    ) -> StudySession | None:

        stmt = (
            select(StudySession)
            .where(
                StudySession.id == session_id
            )
        )

        return self.db.scalar(stmt)

    # ----------------------------------------------------------

    def get_running_session(
        self,
        user_id: UUID,
    ) -> StudySession | None:
        """
        Returns the currently RUNNING session.
        """

        stmt = (
            select(StudySession)
            .where(
                StudySession.user_id == user_id,
                StudySession.status == StudySessionStatus.RUNNING,
            )
            .limit(1)
        )

        return self.db.scalar(stmt)

    # ----------------------------------------------------------

    def get_paused_session(
        self,
        user_id: UUID,
    ) -> StudySession | None:
        """
        Returns the currently PAUSED session.
        """

        stmt = (
            select(StudySession)
            .where(
                StudySession.user_id == user_id,
                StudySession.status == StudySessionStatus.PAUSED,
            )
            .limit(1)
        )

        return self.db.scalar(stmt)

    # ----------------------------------------------------------

    def get_active_session(
        self,
        user_id: UUID,
    ) -> StudySession | None:
        """
        Returns whichever active session exists.

        Active means:
            • RUNNING
            • PAUSED
        """

        stmt = (
            select(StudySession)
            .where(
                StudySession.user_id == user_id,
                StudySession.status.in_(
                    [
                        StudySessionStatus.RUNNING,
                        StudySessionStatus.PAUSED,
                    ]
                ),
            )
            .limit(1)
        )

        return self.db.scalar(stmt)

    # ----------------------------------------------------------

    def list_sessions(
        self,
        user_id: UUID,
    ) -> list[StudySession]:

        stmt = (
            select(StudySession)
            .where(
                StudySession.user_id == user_id,
            )
            .order_by(
                StudySession.started_at.desc(),
            )
        )

        return list(
            self.db.scalars(stmt).all()
        )

    # ----------------------------------------------------------

    def list_between(
        self,
        *,
        user_id: UUID,
        start: datetime,
        end: datetime,
    ) -> list[StudySession]:

        stmt = (
            select(StudySession)
            .where(
                StudySession.user_id == user_id,
                StudySession.started_at >= start,
                StudySession.started_at <= end,
            )
            .order_by(
                StudySession.started_at.desc(),
            )
        )

        return list(
            self.db.scalars(stmt).all()
        )

    # ==========================================================
    # UPDATE
    # ==========================================================

    def save(
        self,
    ) -> None:
        """
        Flushes pending ORM changes.
        """

        self.db.flush()

    # ==========================================================
    # DELETE
    # ==========================================================

    def delete(
        self,
        session: StudySession,
    ) -> None:

        self.db.delete(session)
        self.db.flush()

    # ==========================================================
    # EXISTS
    # ==========================================================

    def has_active_session(
        self,
        user_id: UUID,
    ) -> bool:

        return (
            self.get_active_session(user_id)
            is not None
        )