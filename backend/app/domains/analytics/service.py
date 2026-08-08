from __future__ import annotations

from uuid import UUID

from sqlalchemy.orm import Session

from app.domains.analytics.repository import AnalyticsRepository
from app.domains.analytics.schema import (
    AnalyticsOverviewResponse,
    SubjectAnalyticsItem,
    SubjectAnalyticsResponse,
)


class AnalyticsService:
    """
    Business logic for Analytics.

    This service is read-only.
    """

    def __init__(
        self,
        repository: AnalyticsRepository,
        db: Session,
    ) -> None:

        self.repository = repository
        self.db = db

    # ==========================================================
    # Overview
    # ==========================================================

    def get_overview(
        self,
        *,
        user_id: UUID,
    ) -> AnalyticsOverviewResponse:

        total_minutes = self.repository.get_total_minutes(
            user_id,
        )

        total_sessions = self.repository.get_total_sessions(
            user_id,
        )

        completed_sessions = (
            self.repository.get_completed_sessions(
                user_id,
            )
        )

        average_session_minutes = (
            self.repository.get_average_session_minutes(
                user_id,
            )
        )

        longest_session_minutes = (
            self.repository.get_longest_session_minutes(
                user_id,
            )
        )

        shortest_session_minutes = (
            self.repository.get_shortest_session_minutes(
                user_id,
            )
        )

        return AnalyticsOverviewResponse(
            total_minutes=total_minutes,
            total_sessions=total_sessions,
            completed_sessions=completed_sessions,
            average_session_minutes=average_session_minutes,
            longest_session_minutes=longest_session_minutes,
            shortest_session_minutes=shortest_session_minutes,
        )

    # ==========================================================
    # Subject Analytics
    # ==========================================================

    def get_subject_statistics(
        self,
        *,
        user_id: UUID,
    ) -> SubjectAnalyticsResponse:

        rows = self.repository.get_subject_statistics(
            user_id,
        )

        subjects = []

        for row in rows:

            subjects.append(
                SubjectAnalyticsItem(
                    subject_name=row[0],
                    total_minutes=row[1] // 60,
                )
            )

        return SubjectAnalyticsResponse(
            items=subjects,
        )