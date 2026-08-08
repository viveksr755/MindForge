from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.domains.study.repository import StudyRepository
from app.domains.study.service import StudyService


def get_study_service(
    db: Session = Depends(get_db),
) -> StudyService:
    """
    Dependency provider for StudyService.
    """

    return StudyService(
        repository=StudyRepository(db),
        db=db,
    )