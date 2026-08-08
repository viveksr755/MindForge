from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.domains.reminders.repository import (
    ReminderRepository,
)
from app.domains.reminders.service import (
    ReminderService,
)


def get_reminder_service(
    db: Session = Depends(get_db),
) -> ReminderService:

    return ReminderService(
        repository=ReminderRepository(db),
        db=db,
    )