from uuid import UUID

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Response,
    status,
)

from app.domains.auth.dependencies import get_current_user
from app.domains.goals.dependencies import get_goal_service
from app.domains.goals.exceptions import (
    GoalAlreadyExistsError,
    GoalNotFoundError,
)
from app.domains.goals.schema import (
    CreateGoalRequest,
    GoalResponse,
    UpdateGoalRequest,
)
from app.domains.goals.service import GoalService
from app.domains.users.models import User


router = APIRouter(
    tags=["Goals"],
)


# ==========================================================
# Create
# ==========================================================

@router.post(
    "/",
    response_model=GoalResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_goal(
    request: CreateGoalRequest,
    current_user: User = Depends(get_current_user),
    service: GoalService = Depends(get_goal_service),
):
    try:
        return service.create_goal(
            user_id=current_user.id,
            request=request,
        )

    except GoalAlreadyExistsError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        )


# ==========================================================
# List
# ==========================================================

@router.get(
    "/",
    response_model=list[GoalResponse],
)
def list_goals(
    current_user: User = Depends(get_current_user),
    service: GoalService = Depends(get_goal_service),
):
    return service.list_goals(
        current_user.id,
    )


# ==========================================================
# Get
# ==========================================================

@router.get(
    "/{goal_id}",
    response_model=GoalResponse,
)
def get_goal(
    goal_id: UUID,
    current_user: User = Depends(get_current_user),
    service: GoalService = Depends(get_goal_service),
):
    try:
        return service.get_goal(
            user_id=current_user.id,
            goal_id=goal_id,
        )

    except GoalNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        )


# ==========================================================
# Update
# ==========================================================

@router.patch(
    "/{goal_id}",
    response_model=GoalResponse,
)
def update_goal(
    goal_id: UUID,
    request: UpdateGoalRequest,
    current_user: User = Depends(get_current_user),
    service: GoalService = Depends(get_goal_service),
):
    try:
        return service.update_goal(
            user_id=current_user.id,
            goal_id=goal_id,
            request=request,
        )

    except GoalNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        )

    except GoalAlreadyExistsError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        )


# ==========================================================
# Delete
# ==========================================================

@router.delete(
    "/{goal_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_goal(
    goal_id: UUID,
    current_user: User = Depends(get_current_user),
    service: GoalService = Depends(get_goal_service),
):
    try:
        service.delete_goal(
            user_id=current_user.id,
            goal_id=goal_id,
        )

        return Response(
            status_code=status.HTTP_204_NO_CONTENT,
        )

    except GoalNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        )