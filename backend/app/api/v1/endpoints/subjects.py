from uuid import UUID

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Response,
    status,
)

from app.domains.auth.dependencies import get_current_user
from app.domains.subjects.dependencies import get_subject_service
from app.domains.subjects.exceptions import (
    SubjectAlreadyExistsError,
    SubjectHasStudySessionsError,
    SubjectNotFoundError,
)
from app.domains.subjects.schema import (
    CreateSubjectRequest,
    SubjectResponse,
    UpdateSubjectRequest,
)
from app.domains.subjects.service import SubjectService
from app.domains.users.models import User

router = APIRouter(
    tags=["Subjects"],
)


# ==========================================================
# Create
# ==========================================================

@router.post(
    "/",
    response_model=SubjectResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_subject(
    request: CreateSubjectRequest,
    current_user: User = Depends(get_current_user),
    service: SubjectService = Depends(get_subject_service),
):
    try:
        return service.create_subject(
            user_id=current_user.id,
            request=request,
        )

    except SubjectAlreadyExistsError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        )


# ==========================================================
# List
# ==========================================================

@router.get(
    "/",
    response_model=list[SubjectResponse],
)
def list_subjects(
    current_user: User = Depends(get_current_user),
    service: SubjectService = Depends(get_subject_service),
):
    return service.list_subjects(
        current_user.id,
    )


# ==========================================================
# Get
# ==========================================================

@router.get(
    "/{subject_id}",
    response_model=SubjectResponse,
)
def get_subject(
    subject_id: UUID,
    current_user: User = Depends(get_current_user),
    service: SubjectService = Depends(get_subject_service),
):
    try:
        return service.get_subject(
            user_id=current_user.id,
            subject_id=subject_id,
        )

    except SubjectNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        )


# ==========================================================
# Update
# ==========================================================

@router.patch(
    "/{subject_id}",
    response_model=SubjectResponse,
)
def update_subject(
    subject_id: UUID,
    request: UpdateSubjectRequest,
    current_user: User = Depends(get_current_user),
    service: SubjectService = Depends(get_subject_service),
):
    try:
        return service.update_subject(
            user_id=current_user.id,
            subject_id=subject_id,
            request=request,
        )

    except SubjectNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        )

    except SubjectAlreadyExistsError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        )


# ==========================================================
# Archive
# ==========================================================

@router.post(
    "/{subject_id}/archive",
    response_model=SubjectResponse,
)
def archive_subject(
    subject_id: UUID,
    current_user: User = Depends(get_current_user),
    service: SubjectService = Depends(get_subject_service),
):
    try:
        return service.archive_subject(
            user_id=current_user.id,
            subject_id=subject_id,
        )

    except SubjectNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        )


# ==========================================================
# Unarchive
# ==========================================================

@router.post(
    "/{subject_id}/unarchive",
    response_model=SubjectResponse,
)
def unarchive_subject(
    subject_id: UUID,
    current_user: User = Depends(get_current_user),
    service: SubjectService = Depends(get_subject_service),
):
    try:
        return service.unarchive_subject(
            user_id=current_user.id,
            subject_id=subject_id,
        )

    except SubjectNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        )


# ==========================================================
# Delete
# ==========================================================

@router.delete(
    "/{subject_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_subject(
    subject_id: UUID,
    current_user: User = Depends(get_current_user),
    service: SubjectService = Depends(get_subject_service),
):
    try:
        service.delete_subject(
            user_id=current_user.id,
            subject_id=subject_id,
        )

        return Response(
            status_code=status.HTTP_204_NO_CONTENT,
        )

    except SubjectNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        )

    except SubjectHasStudySessionsError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        )