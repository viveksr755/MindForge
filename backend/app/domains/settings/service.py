from __future__ import annotations

from uuid import UUID

from sqlalchemy.orm import Session

from app.domains.settings.model import Settings
from app.domains.settings.repository import SettingsRepository
from app.domains.settings.schema import (
    SettingsResponse,
    UpdateSettingsRequest,
)


class SettingsService:
    """
    Business logic for Settings.

    One Settings record exists per user.
    """

    def __init__(
        self,
        repository: SettingsRepository,
        db: Session,
    ) -> None:

        self.repository = repository
        self.db = db

    # ==========================================================
    # Helpers
    # ==========================================================

    def _get_or_create(
        self,
        user_id: UUID,
    ) -> Settings:

        settings = self.repository.get_by_user_id(
            user_id,
        )

        if settings is not None:
            return settings

        settings = Settings(
            user_id=user_id,
        )

        settings = self.repository.create(
            settings,
        )

        self.db.commit()
        self.db.refresh(settings)

        return settings

    # ==========================================================
    # Get Settings
    # ==========================================================

    def get_settings(
        self,
        *,
        user_id: UUID,
    ) -> SettingsResponse:

        settings = self._get_or_create(
            user_id,
        )

        return SettingsResponse.model_validate(
            settings,
        )

    # ==========================================================
    # Update Settings
    # ==========================================================

    def update_settings(
        self,
        *,
        user_id: UUID,
        request: UpdateSettingsRequest,
    ) -> SettingsResponse:

        settings = self._get_or_create(
            user_id,
        )

        update_data = request.model_dump(
            exclude_unset=True,
        )

        for field, value in update_data.items():
            setattr(
                settings,
                field,
                value,
            )

        self.repository.save()

        self.db.commit()
        self.db.refresh(settings)

        return SettingsResponse.model_validate(
            settings,
        )