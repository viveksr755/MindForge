from __future__ import annotations

from datetime import datetime
from uuid import UUID

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)

from app.domains.settings.model import Theme


# ==========================================================
# Request
# ==========================================================

class UpdateSettingsRequest(BaseModel):

    theme: Theme | None = None

    idle_timeout_minutes: int | None = Field(
        default=None,
        ge=1,
        le=120,
    )

    daily_goal_minutes: int | None = Field(
        default=None,
        ge=1,
    )

    pomodoro_work_minutes: int | None = Field(
        default=None,
        ge=1,
    )

    pomodoro_break_minutes: int | None = Field(
        default=None,
        ge=1,
    )

    notifications_enabled: bool | None = None

    auto_start_timer: bool | None = None


# ==========================================================
# Response
# ==========================================================

class SettingsResponse(BaseModel):

    model_config = ConfigDict(
        from_attributes=True,
    )

    id: UUID

    user_id: UUID

    theme: Theme

    idle_timeout_minutes: int

    daily_goal_minutes: int

    pomodoro_work_minutes: int

    pomodoro_break_minutes: int

    notifications_enabled: bool

    auto_start_timer: bool

    created_at: datetime

    updated_at: datetime