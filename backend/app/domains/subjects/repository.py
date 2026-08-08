from __future__ import annotations

from uuid import UUID

from sqlalchemy import  select
from sqlalchemy.orm import Session

from app.domains.subjects.model import Subject


class SubjectRepository:
    """
    Repository responsible ONLY for database access.
    """

    def __init__(
        self,
        db: Session,
    ) -> None:
        self.db = db

    # ==========================================================
    # Create
    # ==========================================================

    def create(
        self,
        subject: Subject,
    ) -> Subject:

        self.db.add(subject)
        self.db.flush()
        self.db.refresh(subject)

        return subject

    # ==========================================================
    # Read
    # ==========================================================

    def get_by_id(
        self,
        subject_id: UUID,
    ) -> Subject | None:

        stmt = (
            select(Subject)
            .where(
                Subject.id == subject_id
            )
        )

        return self.db.scalar(stmt)

    def get_by_name(
    self,
    *,
    user_id: UUID,
    name: str,
    ) -> Subject | None:

        stmt = (
            select(Subject)
            .where(
                Subject.user_id == user_id,
                Subject.name == name.strip(),
            )
        )

        return self.db.scalar(stmt)

    def list_subjects(
        self,
        user_id: UUID,
    ) -> list[Subject]:

        stmt = (
            select(Subject)
            .where(
                Subject.user_id == user_id
            )
            .order_by(
                Subject.name.asc()
            )
        )

        return list(
            self.db.scalars(stmt).all()
        )

    # ==========================================================
    # Update
    # ==========================================================

    def save(
        self,
    ) -> None:

        self.db.flush()

    # ==========================================================
    # Delete
    # ==========================================================

    def delete(
        self,
        subject: Subject,
    ) -> None:

        self.db.delete(subject)
        self.db.flush()