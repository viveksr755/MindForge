from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.domains.subjects.repository import SubjectRepository
from app.domains.subjects.service import SubjectService


def get_subject_service(
    db: Session = Depends(get_db),
) -> SubjectService:

    repository = SubjectRepository(db)

    return SubjectService(
        repository=repository,
        db=db,
    )