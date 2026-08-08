from __future__ import annotations

from uuid import UUID

from sqlalchemy.orm import Session

from app.domains.dashboard.repository import DashboardRepository
from app.domains.dashboard.schema import (
    DashboardResponse,
    SubjectStatistics,
)


class DashboardService:
    """
    Business logic for Dashboard.

    Responsibilities
    ----------------
    • Aggregate dashboard statistics
    • Calculate progress percentages
    • Return a single DashboardResponse

    This service is READ ONLY.
    """

    def __init__(
        self,
        repository: DashboardRepository,
        db: Session,
    ) -> None:

        self.repository = repository
        self.db = db

    # ==========================================================
    # Dashboard
    # ==========================================================

    def get_dashboard(
        self,
        *,
        user_id: UUID,
    ) -> DashboardResponse:

        # ------------------------------------------------------
        # Study Time
        # ------------------------------------------------------

        today_minutes = self.repository.get_today_minutes(
            user_id
        )

        week_minutes = self.repository.get_week_minutes(
            user_id
        )

        month_minutes = self.repository.get_month_minutes(
            user_id
        )

        # ------------------------------------------------------
        # Daily Goal
        # ------------------------------------------------------

        daily_goal = self.repository.get_daily_goal(
            user_id
        )

        today_goal_minutes = (
            daily_goal.target_minutes
            if daily_goal is not None
            else 0
        )

        if today_goal_minutes == 0:
            progress = 0.0
        else:
            progress = round(
                (
                    today_minutes
                    / today_goal_minutes
                )
                * 100,
                2,
            )

        # ------------------------------------------------------
        # Sessions
        # ------------------------------------------------------

        total_sessions = (
            self.repository.get_total_sessions(
                user_id
            )
        )

        completed_sessions = (
            self.repository.get_completed_sessions(
                user_id
            )
        )

        running_session = (
            self.repository.has_running_session(
                user_id
            )
        )

        # ------------------------------------------------------
        # Subjects
        # ------------------------------------------------------

        subjects = []

        rows = self.repository.get_subject_statistics(
            user_id
        )

        for row in rows:

            subjects.append(

                SubjectStatistics(

                    subject_id=row[0],

                    subject_name=row[1],

                    total_minutes=row[2] // 60,

                )

            )

        # ------------------------------------------------------
        # Response
        # ------------------------------------------------------

        return DashboardResponse(

            today_minutes=today_minutes,

            today_goal_minutes=today_goal_minutes,

            today_progress_percent=progress,

            week_minutes=week_minutes,

            month_minutes=month_minutes,

            total_sessions=total_sessions,

            completed_sessions=completed_sessions,

            running_session=running_session,

            subjects=subjects,

        )