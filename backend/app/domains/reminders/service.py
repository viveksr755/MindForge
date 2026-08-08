from __future__ import annotations

from uuid import UUID

from sqlalchemy.orm import Session

from app.domains.reminders.model import Reminder
from app.domains.reminders.repository import ReminderRepository
from app.domains.reminders.schema import (
    CreateReminderRequest,
    ReminderResponse,
    UpdateReminderRequest,
)

from app.domains.reminders.exceptions import (
    ReminderNotFoundError,
)



class ReminderService:
    """
    Business logic for Reminders.
    """

    def __init__(
        self,
        repository: ReminderRepository,
        db: Session,
    ) -> None:

        self.repository = repository
        self.db = db

    # ==========================================================
    # Create
    # ==========================================================

    def create_reminder(
        self,
        *,
        user_id: UUID,
        request: CreateReminderRequest,
    ) -> ReminderResponse:

        reminder = Reminder(
            user_id=user_id,
            title=request.title,
            message=request.message,
            reminder_type=request.reminder_type,
            repeat_type=request.repeat_type,
            reminder_time=request.reminder_time,
            days_of_week=request.days_of_week,
            enabled=request.enabled,
        )

        reminder = self.repository.create(
            reminder,
        )

        self.db.commit()
        self.db.refresh(reminder)

        return ReminderResponse.model_validate(
            reminder,
        )

    # ==========================================================
    # Get
    # ==========================================================

    def get_reminder(
        self,
        *,
        user_id: UUID,
        reminder_id: UUID,
    ) -> ReminderResponse:

        reminder = self.repository.get_by_id(
            reminder_id,
        )

        if reminder is None or reminder.user_id != user_id:
            raise ReminderNotFoundError()

        return ReminderResponse.model_validate(
            reminder,
        )

    # ==========================================================
    # List
    # ==========================================================

    def list_reminders(
        self,
        *,
        user_id: UUID,
    ) -> list[ReminderResponse]:

        reminders = self.repository.list_by_user(
            user_id,
        )

        return [
            ReminderResponse.model_validate(
                reminder,
            )
            for reminder in reminders
        ]

    # ==========================================================
    # Update
    # ==========================================================

    def update_reminder(
        self,
        *,
        user_id: UUID,
        reminder_id: UUID,
        request: UpdateReminderRequest,
    ) -> ReminderResponse:

        reminder = self.repository.get_by_id(
            reminder_id,
        )

        if reminder is None or reminder.user_id != user_id:
            raise ReminderNotFoundError()

        update_data = request.model_dump(
            exclude_unset=True,
        )

        for field, value in update_data.items():
            setattr(
                reminder,
                field,
                value,
            )

        self.repository.save()

        self.db.commit()
        self.db.refresh(reminder)

        return ReminderResponse.model_validate(
            reminder,
        )

    # ==========================================================
    # Delete
    # ==========================================================

    def delete_reminder(
        self,
        *,
        user_id: UUID,
        reminder_id: UUID,
    ) -> None:

        reminder = self.repository.get_by_id(
            reminder_id,
        )

        if reminder is None or reminder.user_id != user_id:
            raise ReminderNotFoundError()

        self.repository.delete(
            reminder,
        )

        self.db.commit()