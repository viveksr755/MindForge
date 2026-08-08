from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)

from app.domains.goals.model import GoalType


# ==========================================================
# Requests
# ==========================================================

class CreateGoalRequest(BaseModel):

    name: str = Field(
        min_length=1,
        max_length=100,
    )

    goal_type: GoalType

    target_minutes: int = Field(
        gt=0,
    )


class UpdateGoalRequest(BaseModel):

    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=100,
    )

    target_minutes: int | None = Field(
        default=None,
        gt=0,
    )

    is_active: bool | None = None


# ==========================================================
# Responses
# ==========================================================

class GoalResponse(BaseModel):

    model_config = ConfigDict(
        from_attributes=True,
    )

    id: UUID

    user_id: UUID

    name: str

    goal_type: GoalType

    target_minutes: int

    is_active: bool

    created_at: datetime

    updated_at: datetime


class GoalListResponse(BaseModel):

    goals: list[GoalResponse]