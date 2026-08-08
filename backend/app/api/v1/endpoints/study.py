from uuid import UUID

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Response,
    status,
)

from app.domains.auth.dependencies import get_current_user
from app.domains.study.dependencies import get_study_service
from app.domains.study.exceptions import (
    NoRunningStudySessionError,
    StudySessionAlreadyPausedError,
    StudySessionAlreadyRunningError,
    StudySessionNotFoundError,
    StudySessionNotPausedError,
)
from app.domains.study.schema import (
    StartStudySessionRequest,
    StopStudySessionRequest,
    StudySessionResponse,
    UpdateStudySessionRequest,
)
from app.domains.study.service import StudyService
from app.domains.users.models import User

router = APIRouter(
    tags=["Study"],
)


# ==========================================================
# Start
# ==========================================================

@router.post(
    "/start",
    response_model=StudySessionResponse,
)
def start(
    request: StartStudySessionRequest,
    current_user: User = Depends(get_current_user),
    service: StudyService = Depends(get_study_service),
):
    try:
        return service.start_session(
            user_id=current_user.id,
            request=request,
        )

    except StudySessionAlreadyRunningError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        )


# ==========================================================
# Pause
# ==========================================================

@router.post(
    "/pause",
    response_model=StudySessionResponse,
)
def pause(
    current_user: User = Depends(get_current_user),
    service: StudyService = Depends(get_study_service),
):
    try:
        return service.pause_session(
            user_id=current_user.id,
        )

    except NoRunningStudySessionError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        )

    except StudySessionAlreadyPausedError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        )


# ==========================================================
# Resume
# ==========================================================

@router.post(
    "/resume",
    response_model=StudySessionResponse,
)
def resume(
    current_user: User = Depends(get_current_user),
    service: StudyService = Depends(get_study_service),
):
    try:
        return service.resume_session(
            user_id=current_user.id,
        )

    except StudySessionNotPausedError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        )


# ==========================================================
# Stop
# ==========================================================

@router.post(
    "/stop",
    response_model=StudySessionResponse,
)
def stop(
    request: StopStudySessionRequest,
    current_user: User = Depends(get_current_user),
    service: StudyService = Depends(get_study_service),
):
    try:
        return service.stop_session(
            user_id=current_user.id,
            request=request,
        )

    except NoRunningStudySessionError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        )


# ==========================================================
# List
# ==========================================================

@router.get(
    "/",
    response_model=list[StudySessionResponse],
)
def list_sessions(
    current_user: User = Depends(get_current_user),
    service: StudyService = Depends(get_study_service),
):
    return service.list_sessions(
        current_user.id,
    )


# ==========================================================
# Get
# ==========================================================

@router.get(
    "/{session_id}",
    response_model=StudySessionResponse,
)
def get_session(
    session_id: UUID,
    current_user: User = Depends(get_current_user),
    service: StudyService = Depends(get_study_service),
):
    try:
        return service.get_session(
            user_id=current_user.id,
            session_id=session_id,
        )

    except StudySessionNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        )


# ==========================================================
# Update
# ==========================================================

@router.patch(
    "/{session_id}",
    response_model=StudySessionResponse,
)
def update(
    session_id: UUID,
    request: UpdateStudySessionRequest,
    current_user: User = Depends(get_current_user),
    service: StudyService = Depends(get_study_service),
):
    try:
        return service.update_session(
            user_id=current_user.id,
            session_id=session_id,
            request=request,
        )

    except StudySessionNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        )


# ==========================================================
# Delete
# ==========================================================

@router.delete(
    "/{session_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete(
    session_id: UUID,
    current_user: User = Depends(get_current_user),
    service: StudyService = Depends(get_study_service),
):
    try:
        service.delete_session(
            user_id=current_user.id,
            session_id=session_id,
        )

        return Response(
            status_code=status.HTTP_204_NO_CONTENT,
        )

    except StudySessionNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        )