from __future__ import annotations

from uuid import UUID

from pydantic import BaseModel


# ==========================================================
# Subject Statistics
# ==========================================================

class SubjectStatistics(BaseModel):

    subject_id: UUID | None

    subject_name: str

    total_minutes: int


# ==========================================================
# Dashboard Response
# ==========================================================

class DashboardResponse(BaseModel):

    # Today's Progress
    today_minutes: int

    today_goal_minutes: int

    today_progress_percent: float

    # Weekly / Monthly

    week_minutes: int

    month_minutes: int

    # Sessions

    total_sessions: int

    completed_sessions: int

    running_session: bool

    # Subjects

    subjects: list[SubjectStatistics]