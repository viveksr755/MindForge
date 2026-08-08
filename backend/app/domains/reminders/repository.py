from __future__ import annotations

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domains.reminders.model import Reminder


class ReminderRepository:
    """
    Repository for Reminder persistence.

    Contains ONLY database operations.
    """

    def __init__(
        self,
        db: Session,
    ) -> None:

        self.db = db

    # ==========================================================
    # Create
    # ==========================================================

    def create(
        self,
        reminder: Reminder,
    ) -> Reminder:

        self.db.add(reminder)
        self.db.flush()
        self.db.refresh(reminder)

        return reminder

    # ==========================================================
    # Read
    # ==========================================================

    def get_by_id(
        self,
        reminder_id: UUID,
    ) -> Reminder | None:

        stmt = (
            select(Reminder)
            .where(
                Reminder.id == reminder_id,
            )
        )

        return self.db.scalar(stmt)

    # ----------------------------------------------------------

    def list_by_user(
        self,
        user_id: UUID,
    ) -> list[Reminder]:

        stmt = (
            select(Reminder)
            .where(
                Reminder.user_id == user_id,
            )
            .order_by(
                Reminder.reminder_time.asc(),
            )
        )

        return list(
            self.db.scalars(stmt).all()
        )

    # ==========================================================
    # Update
    # ==========================================================

    def save(
        self,
    ) -> None:

        self.db.flush()

    # ==========================================================
    # Delete
    # ==========================================================

    def delete(
        self,
        reminder: Reminder,
    ) -> None:

        self.db.delete(reminder)
        self.db.flush()