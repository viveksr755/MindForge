from fastapi import (
    APIRouter,
    Depends,
)

from app.domains.auth.dependencies import (
    get_current_user,
)
from app.domains.settings.dependencies import (
    get_settings_service,
)
from app.domains.settings.schema import (
    SettingsResponse,
    UpdateSettingsRequest,
)
from app.domains.settings.service import (
    SettingsService,
)
from app.domains.users.models import User


router = APIRouter(
    tags=["Settings"],
)


# ==========================================================
# Get Settings
# ==========================================================

@router.get(
    "/",
    response_model=SettingsResponse,
)
def get_settings(
    current_user: User = Depends(
        get_current_user,
    ),
    service: SettingsService = Depends(
        get_settings_service,
    ),
):

    return service.get_settings(
        user_id=current_user.id,
    )


# ==========================================================
# Update Settings
# ==========================================================

@router.patch(
    "/",
    response_model=SettingsResponse,
)
def update_settings(
    request: UpdateSettingsRequest,
    current_user: User = Depends(
        get_current_user,
    ),
    service: SettingsService = Depends(
        get_settings_service,
    ),
):

    return service.update_settings(
        user_id=current_user.id,
        request=request,
    )