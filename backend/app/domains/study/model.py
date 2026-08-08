from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import (
    DateTime,
    Enum as SqlEnum,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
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
    from app.domains.subjects.model import Subject


class StudySessionStatus(str, Enum):
    """
    Current state of a study session.
    """

    RUNNING = "RUNNING"
    PAUSED = "PAUSED"
    COMPLETED = "COMPLETED"


class StudySession(
    UUIDPrimaryKeyMixin,
    TimestampMixin,
    Base,
):
    """
    Represents a single study session.

    Business Rules
    --------------
    • Only one active session (RUNNING or PAUSED) may exist.
    • Duration is calculated by the backend.
    • Pause duration is accumulated automatically.
    """

    __tablename__ = "study_sessions"

    # ==========================================================
    # Relationships
    # ==========================================================

    user_id: Mapped[UUID] = mapped_column(
        ForeignKey(
            "users.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    subject_id: Mapped[UUID | None] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey(
            "subjects.id",
            ondelete="SET NULL",
        ),
        nullable=True,
        index=True,
    )

    user: Mapped["User"] = relationship(
        "User",
        back_populates="study_sessions",
    )

    subject: Mapped["Subject | None"] = relationship(
        "Subject",
        back_populates="study_sessions",
    )

    # ==========================================================
    # Session Information
    # ==========================================================

    topic: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    notes: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    status: Mapped[StudySessionStatus] = mapped_column(
        SqlEnum(
            StudySessionStatus,
            name="study_session_status",
        ),
        default=StudySessionStatus.RUNNING,
        nullable=False,
    )

    # ==========================================================
    # Timing
    # ==========================================================

    started_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    ended_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    paused_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    study_duration_seconds: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    pause_duration_seconds: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    # ==========================================================
    # Helper Properties
    # ==========================================================

    @property
    def is_running(self) -> bool:
        return self.status == StudySessionStatus.RUNNING

    @property
    def is_paused(self) -> bool:
        return self.status == StudySessionStatus.PAUSED

    @property
    def is_completed(self) -> bool:
        return self.status == StudySessionStatus.COMPLETED