from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.domains.analytics.repository import (
    AnalyticsRepository,
)
from app.domains.analytics.service import (
    AnalyticsService,
)


def get_analytics_service(
    db: Session = Depends(get_db),
) -> AnalyticsService:
    """
    Dependency provider for AnalyticsService.
    """

    return AnalyticsService(
        repository=AnalyticsRepository(db),
        db=db,
    )