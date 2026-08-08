from uuid import UUID

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Response,
    status,
)

from app.domains.auth.dependencies import (
    get_current_user,
)
from app.domains.reminders.dependencies import (
    get_reminder_service,
)
from app.domains.reminders.schema import (
    CreateReminderRequest,
    ReminderResponse,
    UpdateReminderRequest,
)
from app.domains.reminders.exceptions import (
    ReminderNotFoundError,
)
from app.domains.reminders.service import (
    ReminderService,
)
from app.domains.users.models import User


router = APIRouter(
    tags=["Reminders"],
)


# ==========================================================
# Create
# ==========================================================

@router.post(
    "/",
    response_model=ReminderResponse,
)
def create_reminder(
    request: CreateReminderRequest,
    current_user: User = Depends(get_current_user),
    service: ReminderService = Depends(get_reminder_service),
):
    return service.create_reminder(
        user_id=current_user.id,
        request=request,
    )


# ==========================================================
# List
# ==========================================================

@router.get(
    "/",
    response_model=list[ReminderResponse],
)
def list_reminders(
    current_user: User = Depends(get_current_user),
    service: ReminderService = Depends(get_reminder_service),
):
    return service.list_reminders(
        user_id=current_user.id,
    )


# ==========================================================
# Get
# ==========================================================

@router.get(
    "/{reminder_id}",
    response_model=ReminderResponse,
)
def get_reminder(
    reminder_id: UUID,
    current_user: User = Depends(get_current_user),
    service: ReminderService = Depends(get_reminder_service),
):
    try:
        return service.get_reminder(
            user_id=current_user.id,
            reminder_id=reminder_id,
        )
    except ReminderNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Reminder not found.",
        )


# ==========================================================
# Update
# ==========================================================

@router.patch(
    "/{reminder_id}",
    response_model=ReminderResponse,
)
def update_reminder(
    reminder_id: UUID,
    request: UpdateReminderRequest,
    current_user: User = Depends(get_current_user),
    service: ReminderService = Depends(get_reminder_service),
):
    try:
        return service.update_reminder(
            user_id=current_user.id,
            reminder_id=reminder_id,
            request=request,
        )
    except ReminderNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Reminder not found.",
        )


# ==========================================================
# Delete
# ==========================================================

@router.delete(
    "/{reminder_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_reminder(
    reminder_id: UUID,
    current_user: User = Depends(get_current_user),
    service: ReminderService = Depends(get_reminder_service),
):
    try:
        service.delete_reminder(
            user_id=current_user.id,
            reminder_id=reminder_id,
        )

        return Response(
            status_code=status.HTTP_204_NO_CONTENT,
        )

    except ReminderNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Reminder not found.",
        )