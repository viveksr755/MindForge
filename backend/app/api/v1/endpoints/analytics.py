from fastapi import (
    APIRouter,
    Depends,
)

from app.domains.analytics.dependencies import (
    get_analytics_service,
)
from app.domains.analytics.schema import (
    AnalyticsOverviewResponse,
    SubjectAnalyticsResponse,
)
from app.domains.analytics.service import (
    AnalyticsService,
)
from app.domains.auth.dependencies import (
    get_current_user,
)
from app.domains.users.models import User


router = APIRouter(
    tags=["Analytics"],
)


# ==========================================================
# Overview
# ==========================================================

@router.get(
    "/overview",
    response_model=AnalyticsOverviewResponse,
)
def get_overview(
    current_user: User = Depends(
        get_current_user,
    ),
    service: AnalyticsService = Depends(
        get_analytics_service,
    ),
):

    return service.get_overview(
        user_id=current_user.id,
    )


# ==========================================================
# Subject Statistics
# ==========================================================

@router.get(
    "/subjects",
    response_model=SubjectAnalyticsResponse,
)
def get_subject_statistics(
    current_user: User = Depends(
        get_current_user,
    ),
    service: AnalyticsService = Depends(
        get_analytics_service,
    ),
):

    return service.get_subject_statistics(
        user_id=current_user.id,
    )