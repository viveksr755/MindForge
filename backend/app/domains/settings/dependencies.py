from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.domains.settings.repository import SettingsRepository
from app.domains.settings.service import SettingsService


def get_settings_service(
    db: Session = Depends(get_db),
) -> SettingsService:
    """
    Dependency provider for SettingsService.
    """

    return SettingsService(
        repository=SettingsRepository(db),
        db=db,
    )