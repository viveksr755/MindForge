from __future__ import annotations

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domains.settings.model import Settings


class SettingsRepository:
    """
    Repository for user settings.

    Contains ONLY database operations.
    """

    def __init__(
        self,
        db: Session,
    ) -> None:

        self.db = db

    # ==========================================================
    # Read
    # ==========================================================

    def get_by_user_id(
        self,
        user_id: UUID,
    ) -> Settings | None:

        stmt = (
            select(Settings)
            .where(
                Settings.user_id == user_id,
            )
            .limit(1)
        )

        return self.db.scalar(stmt)

    # ==========================================================
    # Create
    # ==========================================================

    def create(
        self,
        settings: Settings,
    ) -> Settings:

        self.db.add(settings)
        self.db.flush()
        self.db.refresh(settings)

        return settings

    # ==========================================================
    # Update
    # ==========================================================

    def save(
        self,
    ) -> None:

        self.db.flush()