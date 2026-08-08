from typing import TYPE_CHECKING

from sqlalchemy import Boolean, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.db.mixins import TimestampMixin, UUIDPrimaryKeyMixin
from app.domains.sessions.models import UserSession
from app.core.config import Settings
from app.domains.reminders.model import Reminder


if TYPE_CHECKING:
    from app.domains.study.model import StudySession
    from app.domains.goals.model import Goal
    from app.domains.subjects.model import Subject


class User(
    UUIDPrimaryKeyMixin,
    TimestampMixin,
    Base,
):
    __tablename__ = "users"

    # ==========================================================
    # Authentication Sessions
    # ==========================================================

    sessions: Mapped[list["UserSession"]] = relationship(
        "UserSession",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    # ==========================================================
    # Study Sessions
    # ==========================================================

    study_sessions: Mapped[list["StudySession"]] = relationship(
        "StudySession",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    # ==========================================================
    # User Information
    # ==========================================================

    username: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
        index=True,
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        nullable=False,
        index=True,
    )

    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    # ==========================================================
    # Subjects
    # ==========================================================

    subjects: Mapped[list["Subject"]] = relationship(
        "Subject",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    # ==========================================================
    # Goals
    # ==========================================================

    goals: Mapped[list["Goal"]] = relationship(
        "Goal",
        back_populates="user",
        cascade="all, delete-orphan",
    )

    # ==========================================================
    # Settings
    # ==========================================================

    settings: Mapped["Settings | None"] = relationship(
        "Settings",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan",
    )

    # ==========================================================
    # Reminders
    # ==========================================================

    reminders: Mapped[list["Reminder"]] = relationship(
        "Reminder",
        back_populates="user",
        cascade="all, delete-orphan",
    )