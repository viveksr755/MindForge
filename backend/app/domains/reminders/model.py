from __future__ import annotations

from enum import Enum
from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
    Enum as SqlEnum,
    ForeignKey,
    String,
    Text,
    Time,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.db.base import Base
from app.db.mixins import (
    TimestampMixin,
    UUIDPrimaryKeyMixin,
)

if TYPE_CHECKING:
    from app.domains.users.models import User


# ==========================================================
# Reminder Type
# ==========================================================

class ReminderType(str, Enum):

    STUDY = "STUDY"

    CUSTOM = "CUSTOM"


# ==========================================================
# Repeat Type
# ==========================================================

class RepeatType(str, Enum):

    ONCE = "ONCE"

    DAILY = "DAILY"

    WEEKDAYS = "WEEKDAYS"

    WEEKLY = "WEEKLY"

    CUSTOM = "CUSTOM"


# ==========================================================
# Reminder Model
# ==========================================================

class Reminder(
    UUIDPrimaryKeyMixin,
    TimestampMixin,
    Base,
):

    __tablename__ = "reminders"

    # ==========================================================
    # Relationship
    # ==========================================================

    user_id: Mapped[UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey(
            "users.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    user: Mapped["User"] = relationship(
        "User",
        back_populates="reminders",
    )

    # ==========================================================
    # Reminder
    # ==========================================================

    title: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    message: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    reminder_type: Mapped[ReminderType] = mapped_column(
        SqlEnum(
            ReminderType,
            name="reminder_type",
        ),
        default=ReminderType.STUDY,
        nullable=False,
    )

    repeat_type: Mapped[RepeatType] = mapped_column(
        SqlEnum(
            RepeatType,
            name="repeat_type",
        ),
        default=RepeatType.DAILY,
        nullable=False,
    )

    reminder_time: Mapped[Time] = mapped_column(
        Time,
        nullable=False,
    )

    days_of_week: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    enabled: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )