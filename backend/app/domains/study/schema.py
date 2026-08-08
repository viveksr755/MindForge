from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.domains.study.model import StudySessionStatus


# ==========================================================
# Requests
# ==========================================================

class StartStudySessionRequest(BaseModel):
    subject_id: UUID | None = None
    topic: str = Field(
        min_length=1,
        max_length=255,
    )
    notes: str | None = None


class PauseStudySessionRequest(BaseModel):
    pass


class ResumeStudySessionRequest(BaseModel):
    pass


class StopStudySessionRequest(BaseModel):
    notes: str | None = None


class UpdateStudySessionRequest(BaseModel):
    subject_id: UUID | None = None
    topic: str | None = Field(
        default=None,
        max_length=255,
    )
    notes: str | None = None


# ==========================================================
# Responses
# ==========================================================

class StudySessionResponse(BaseModel):

    model_config = ConfigDict(
        from_attributes=True,
    )

    id: UUID

    user_id: UUID

    subject_id: UUID | None

    topic: str

    notes: str | None

    status: StudySessionStatus

    started_at: datetime

    ended_at: datetime | None

    paused_at: datetime | None

    study_duration_seconds: int

    pause_duration_seconds: int

    created_at: datetime

    updated_at: datetime


class StudySessionListResponse(BaseModel):

    sessions: list[StudySessionResponse]