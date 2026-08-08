from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.domains.dashboard.repository import DashboardRepository
from app.domains.dashboard.service import DashboardService


def get_dashboard_service(
    db: Session = Depends(get_db),
) -> DashboardService:
    """
    Dependency provider for DashboardService.
    """

    return DashboardService(
        repository=DashboardRepository(db),
        db=db,
    )