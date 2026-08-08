from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


# ==========================================================
# Create
# ==========================================================

class CreateSubjectRequest(BaseModel):

    name: str = Field(
        min_length=1,
        max_length=100,
    )

    description: str | None = None

    color: str | None = None

    icon: str | None = None


# ==========================================================
# Update
# ==========================================================

class UpdateSubjectRequest(BaseModel):

    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=100,
    )

    description: str | None = None

    color: str | None = None

    icon: str | None = None

    is_archived: bool | None = None


# ==========================================================
# Response
# ==========================================================

class SubjectResponse(BaseModel):

    model_config = ConfigDict(
        from_attributes=True,
    )

    id: UUID

    user_id: UUID

    name: str

    description: str | None

    color: str | None

    icon: str | None

    is_archived: bool

    created_at: datetime

    updated_at: datetime


# ==========================================================
# List Response
# ==========================================================

class SubjectListResponse(BaseModel):

    subjects: list[SubjectResponse]