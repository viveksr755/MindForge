from __future__ import annotations

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.domains.study.model import (
    StudySession,
    StudySessionStatus,
)
from app.domains.subjects.model import Subject


class AnalyticsRepository:
    """
    Read-only repository for Analytics.

    Contains only SQL queries.
    """

    def __init__(
        self,
        db: Session,
    ) -> None:

        self.db = db

    # ==========================================================
    # Overview
    # ==========================================================

    def get_total_minutes(
        self,
        user_id,
    ) -> int:

        stmt = (
            select(
                func.coalesce(
                    func.sum(
                        StudySession.study_duration_seconds
                    ),
                    0,
                )
            )
            .where(
                StudySession.user_id == user_id,
                StudySession.status
                == StudySessionStatus.COMPLETED,
            )
        )

        seconds = self.db.scalar(stmt) or 0

        return seconds // 60

    # ----------------------------------------------------------

    def get_total_sessions(
        self,
        user_id,
    ) -> int:

        stmt = (
            select(func.count())
            .select_from(
                StudySession,
            )
            .where(
                StudySession.user_id == user_id,
            )
        )

        return self.db.scalar(stmt) or 0

    # ----------------------------------------------------------

    def get_completed_sessions(
        self,
        user_id,
    ) -> int:

        stmt = (
            select(func.count())
            .select_from(
                StudySession,
            )
            .where(
                StudySession.user_id == user_id,
                StudySession.status
                == StudySessionStatus.COMPLETED,
            )
        )

        return self.db.scalar(stmt) or 0

    # ----------------------------------------------------------

    def get_average_session_minutes(
        self,
        user_id,
    ) -> float:

        stmt = (
            select(
                func.avg(
                    StudySession.study_duration_seconds
                )
            )
            .where(
                StudySession.user_id == user_id,
                StudySession.status
                == StudySessionStatus.COMPLETED,
            )
        )

        seconds = self.db.scalar(stmt)

        if seconds is None:
            return 0.0

        return round(
            seconds / 60,
            2,
        )

    # ----------------------------------------------------------

    def get_longest_session_minutes(
        self,
        user_id,
    ) -> int:

        stmt = (
            select(
                func.max(
                    StudySession.study_duration_seconds
                )
            )
            .where(
                StudySession.user_id == user_id,
                StudySession.status
                == StudySessionStatus.COMPLETED,
            )
        )

        seconds = self.db.scalar(stmt) or 0

        return seconds // 60

    # ----------------------------------------------------------

    def get_shortest_session_minutes(
        self,
        user_id,
    ) -> int:

        stmt = (
            select(
                func.min(
                    StudySession.study_duration_seconds
                )
            )
            .where(
                StudySession.user_id == user_id,
                StudySession.status
                == StudySessionStatus.COMPLETED,
            )
        )

        seconds = self.db.scalar(stmt) or 0

        return seconds // 60

    # ==========================================================
    # Subject Statistics
    # ==========================================================

    def get_subject_statistics(
        self,
        user_id,
    ):

        stmt = (
            select(
                Subject.name,
                func.coalesce(
                    func.sum(
                        StudySession.study_duration_seconds
                    ),
                    0,
                ),
            )
            .join(
                StudySession,
                StudySession.subject_id == Subject.id,
            )
            .where(
                StudySession.user_id == user_id,
                StudySession.status
                == StudySessionStatus.COMPLETED,
            )
            .group_by(
                Subject.name,
            )
            .order_by(
                Subject.name,
            )
        )

        return self.db.execute(stmt).all()