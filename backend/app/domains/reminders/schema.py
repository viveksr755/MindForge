from __future__ import annotations

from datetime import datetime
from datetime import time
from uuid import UUID

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)

from app.domains.reminders.model import (
    ReminderType,
    RepeatType,
)


# ==========================================================
# Requests
# ==========================================================

class CreateReminderRequest(BaseModel):

    title: str = Field(
        min_length=1,
        max_length=100,
    )

    message: str | None = None

    reminder_type: ReminderType = ReminderType.STUDY

    repeat_type: RepeatType = RepeatType.DAILY

    reminder_time: time

    days_of_week: str | None = None

    enabled: bool = True


class UpdateReminderRequest(BaseModel):

    title: str | None = Field(
        default=None,
        max_length=100,
    )

    message: str | None = None

    reminder_type: ReminderType | None = None

    repeat_type: RepeatType | None = None

    reminder_time: time | None = None

    days_of_week: str | None = None

    enabled: bool | None = None


# ==========================================================
# Response
# ==========================================================

class ReminderResponse(BaseModel):

    model_config = ConfigDict(
        from_attributes=True,
    )

    id: UUID

    user_id: UUID

    title: str

    message: str | None

    reminder_type: ReminderType

    repeat_type: RepeatType

    reminder_time: time

    days_of_week: str | None

    enabled: bool

    created_at: datetime

    updated_at: datetime