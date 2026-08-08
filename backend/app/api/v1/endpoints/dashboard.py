from fastapi import (
    APIRouter,
    Depends,
)

from app.domains.auth.dependencies import (
    get_current_user,
)
from app.domains.dashboard.dependencies import (
    get_dashboard_service,
)
from app.domains.dashboard.schema import (
    DashboardResponse,
)
from app.domains.dashboard.service import (
    DashboardService,
)
from app.domains.users.models import User


router = APIRouter(
    tags=["Dashboard"],
)


# ==========================================================
# Dashboard
# ==========================================================

@router.get(
    "/",
    response_model=DashboardResponse,
)
def get_dashboard(
    current_user: User = Depends(
        get_current_user,
    ),
    service: DashboardService = Depends(
        get_dashboard_service,
    ),
):

    return service.get_dashboard(
        user_id=current_user.id,
    )