"""
Import every SQLAlchemy model here.

Alembic imports this module so every ORM model
is registered with Base.metadata.
"""

from app.domains.users.models import User
from app.domains.sessions.models import UserSession
from app.domains.study.model import StudySession
from app.domains.subjects.model import Subject
from app.domains.goals.model import Goal
from app.domains.settings.model import Settings
from app.domains.reminders.model import Reminder

__all__ = [
    "User",
    "UserSession",
    "StudySession",
    "Subject",
    "Goal",
    "Reminder",
    "Settings"
]