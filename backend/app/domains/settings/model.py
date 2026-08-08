from __future__ import annotations

from enum import Enum
from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
    Enum as SqlEnum,
    ForeignKey,
    Integer,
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


class Theme(str, Enum):
    SYSTEM = "SYSTEM"
    LIGHT = "LIGHT"
    DARK = "DARK"


class Settings(
    UUIDPrimaryKeyMixin,
    TimestampMixin,
    Base,
):
    """
    User preferences.

    One settings record exists for every user.
    """

    __tablename__ = "settings"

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
        unique=True,
        index=True,
    )

    user: Mapped["User"] = relationship(
        "User",
        back_populates="settings",
    )

    # ==========================================================
    # Appearance
    # ==========================================================

    theme: Mapped[Theme] = mapped_column(
        SqlEnum(
            Theme,
            name="theme_type",
        ),
        default=Theme.SYSTEM,
        nullable=False,
    )

    # ==========================================================
    # Study Preferences
    # ==========================================================

    idle_timeout_minutes: Mapped[int] = mapped_column(
        Integer,
        default=5,
        nullable=False,
    )

    daily_goal_minutes: Mapped[int] = mapped_column(
        Integer,
        default=240,
        nullable=False,
    )

    # ==========================================================
    # Pomodoro
    # ==========================================================

    pomodoro_work_minutes: Mapped[int] = mapped_column(
        Integer,
        default=25,
        nullable=False,
    )

    pomodoro_break_minutes: Mapped[int] = mapped_column(
        Integer,
        default=5,
        nullable=False,
    )

    # ==========================================================
    # Notifications
    # ==========================================================

    notifications_enabled: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    auto_start_timer: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )