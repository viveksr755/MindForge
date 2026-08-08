from __future__ import annotations

from datetime import UTC, datetime, timedelta
from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.domains.goals.model import Goal, GoalType
from app.domains.study.model import (
    StudySession,
    StudySessionStatus,
)
from app.domains.subjects.model import Subject


class DashboardRepository:
    """
    Read-only repository for dashboard statistics.
    """

    def __init__(
        self,
        db: Session,
    ) -> None:
        self.db = db

    # ==========================================================
    # Helpers
    # ==========================================================

    @staticmethod
    def _today_range() -> tuple[datetime, datetime]:

        start = datetime.now(UTC).replace(
            hour=0,
            minute=0,
            second=0,
            microsecond=0,
        )

        return start, start + timedelta(days=1)

    @staticmethod
    def _week_range() -> tuple[datetime, datetime]:

        now = datetime.now(UTC)

        start = (
            now - timedelta(days=now.weekday())
        ).replace(
            hour=0,
            minute=0,
            second=0,
            microsecond=0,
        )

        return start, now

    @staticmethod
    def _month_range() -> tuple[datetime, datetime]:

        now = datetime.now(UTC)

        start = now.replace(
            day=1,
            hour=0,
            minute=0,
            second=0,
            microsecond=0,
        )

        return start, now

    # ==========================================================
    # Study Minutes
    # ==========================================================

    def get_today_minutes(
        self,
        user_id: UUID,
    ) -> int:

        start, end = self._today_range()

        stmt = (
            select(
                func.coalesce(
                    func.sum(
                        StudySession.study_duration_seconds,
                    ),
                    0,
                )
            )
            .where(
                StudySession.user_id == user_id,
                StudySession.started_at >= start,
                StudySession.started_at < end,
                StudySession.status
                == StudySessionStatus.COMPLETED,
            )
        )

        seconds = self.db.scalar(stmt) or 0

        return seconds // 60

    # ----------------------------------------------------------

    def get_week_minutes(
        self,
        user_id: UUID,
    ) -> int:

        start, end = self._week_range()

        stmt = (
            select(
                func.coalesce(
                    func.sum(
                        StudySession.study_duration_seconds,
                    ),
                    0,
                )
            )
            .where(
                StudySession.user_id == user_id,
                StudySession.started_at >= start,
                StudySession.started_at <= end,
                StudySession.status
                == StudySessionStatus.COMPLETED,
            )
        )

        seconds = self.db.scalar(stmt) or 0

        return seconds // 60

    # ----------------------------------------------------------

    def get_month_minutes(
        self,
        user_id: UUID,
    ) -> int:

        start, end = self._month_range()

        stmt = (
            select(
                func.coalesce(
                    func.sum(
                        StudySession.study_duration_seconds,
                    ),
                    0,
                )
            )
            .where(
                StudySession.user_id == user_id,
                StudySession.started_at >= start,
                StudySession.started_at <= end,
                StudySession.status
                == StudySessionStatus.COMPLETED,
            )
        )

        seconds = self.db.scalar(stmt) or 0

        return seconds // 60

    # ==========================================================
    # Goals
    # ==========================================================

    def get_daily_goal(
        self,
        user_id: UUID,
    ) -> Goal | None:

        stmt = (
            select(Goal)
            .where(
                Goal.user_id == user_id,
                Goal.goal_type == GoalType.DAILY,
                Goal.is_active.is_(True),
            )
            .limit(1)
        )

        return self.db.scalar(stmt)

    # ==========================================================
    # Sessions
    # ==========================================================

    def get_total_sessions(
        self,
        user_id: UUID,
    ) -> int:

        stmt = (
            select(func.count())
            .select_from(StudySession)
            .where(
                StudySession.user_id == user_id,
            )
        )

        return self.db.scalar(stmt) or 0

    # ----------------------------------------------------------

    def get_completed_sessions(
        self,
        user_id: UUID,
    ) -> int:

        stmt = (
            select(func.count())
            .select_from(StudySession)
            .where(
                StudySession.user_id == user_id,
                StudySession.status
                == StudySessionStatus.COMPLETED,
            )
        )

        return self.db.scalar(stmt) or 0

    # ----------------------------------------------------------

    def has_running_session(
        self,
        user_id: UUID,
    ) -> bool:

        stmt = (
            select(StudySession.id)
            .where(
                StudySession.user_id == user_id,
                StudySession.status
                == StudySessionStatus.RUNNING,
            )
            .limit(1)
        )

        return self.db.scalar(stmt) is not None

    # ==========================================================
    # Subject Statistics
    # ==========================================================

    def get_subject_statistics(
        self,
        user_id: UUID,
    ):

        stmt = (
            select(
                Subject.id,
                Subject.name,
                func.coalesce(
                    func.sum(
                        StudySession.study_duration_seconds,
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
                Subject.id,
                Subject.name,
            )
            .order_by(
                Subject.name,
            )
        )

        return self.db.execute(stmt).all()