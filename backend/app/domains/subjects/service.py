from __future__ import annotations

from uuid import UUID

from sqlalchemy.orm import Session

from app.domains.subjects.exceptions import (
    SubjectAlreadyExistsError,
    SubjectNotFoundError,
    SubjectHasStudySessionsError,
)
from app.domains.subjects.model import Subject
from app.domains.subjects.repository import SubjectRepository
from app.domains.subjects.schema import (
    CreateSubjectRequest,
    UpdateSubjectRequest,
)


class SubjectService:
    """
    Business logic for Subjects.

    Responsibilities
    ----------------
    • Create Subject
    • Get Subject
    • List Subjects
    • Update Subject
    • Delete Subject

    Transactions belong to the Service.
    """

    def __init__(
        self,
        repository: SubjectRepository,
        db: Session,
    ) -> None:

        self.repository = repository
        self.db = db

    # ==========================================================
    # Create
    # ==========================================================

    def create_subject(
        self,
        *,
        user_id: UUID,
        request: CreateSubjectRequest,
    ) -> Subject:

        existing = self.repository.get_by_name(
            user_id=user_id,
            name=request.name,
        )

        if existing is not None:
            raise SubjectAlreadyExistsError()

        subject = Subject(
            user_id=user_id,
            name=request.name.strip(),
            description=request.description,
            color=request.color,
            icon=request.icon,
        )

        subject = self.repository.create(subject)

        self.db.commit()
        self.db.refresh(subject)

        return subject

    # ==========================================================
    # Get
    # ==========================================================

    def get_subject(
        self,
        *,
        user_id: UUID,
        subject_id: UUID,
    ) -> Subject:

        subject = self.repository.get_by_id(
            subject_id
        )

        if subject is None:
            raise SubjectNotFoundError()

        if subject.user_id != user_id:
            raise SubjectNotFoundError()

        return subject

    # ==========================================================
    # List
    # ==========================================================

    def list_subjects(
        self,
        user_id: UUID,
    ) -> list[Subject]:

        return self.repository.list_subjects(
            user_id
        )

        # ==========================================================
    # Update
    # ==========================================================

    def update_subject(
        self,
        *,
        user_id: UUID,
        subject_id: UUID,
        request: UpdateSubjectRequest,
    ) -> Subject:

        subject = self.repository.get_by_id(
            subject_id
        )

        if subject is None:
            raise SubjectNotFoundError()

        if subject.user_id != user_id:
            raise SubjectNotFoundError()

        # ----------------------------------------------
        # Prevent duplicate subject names
        # ----------------------------------------------

        if (
            request.name is not None
            and request.name.strip() != subject.name
        ):

            existing = self.repository.get_by_name(
                user_id=user_id,
                name=request.name.strip(),
            )

            if (
                existing is not None
                and existing.id != subject.id
            ):
                raise SubjectAlreadyExistsError()

            subject.name = request.name.strip()

        if request.description is not None:
            subject.description = request.description

        if request.color is not None:
            subject.color = request.color

        if request.icon is not None:
            subject.icon = request.icon

        if request.is_archived is not None:
            subject.is_archived = request.is_archived

        self.repository.save()

        self.db.commit()
        self.db.refresh(subject)

        return subject

    # ==========================================================
    # Archive
    # ==========================================================

    def archive_subject(
        self,
        *,
        user_id: UUID,
        subject_id: UUID,
    ) -> Subject:

        subject = self.get_subject(
            user_id=user_id,
            subject_id=subject_id,
        )

        subject.is_archived = True

        self.repository.save()

        self.db.commit()
        self.db.refresh(subject)

        return subject

    # ==========================================================
    # Unarchive
    # ==========================================================

    def unarchive_subject(
        self,
        *,
        user_id: UUID,
        subject_id: UUID,
    ) -> Subject:

        subject = self.get_subject(
            user_id=user_id,
            subject_id=subject_id,
        )

        subject.is_archived = False

        self.repository.save()

        self.db.commit()
        self.db.refresh(subject)

        return subject

    # ==========================================================
    # Delete
    # ==========================================================

    def delete_subject(
        self,
        *,
        user_id: UUID,
        subject_id: UUID,
    ) -> None:

        subject = self.get_subject(
            user_id=user_id,
            subject_id=subject_id,
        )

        # ------------------------------------------------------
        # Don't allow deletion if study history exists
        # ------------------------------------------------------

        if subject.study_sessions:
            raise SubjectHasStudySessionsError()

        self.repository.delete(
            subject
        )

        self.db.commit()