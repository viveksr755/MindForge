from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.domains.goals.repository import GoalRepository
from app.domains.goals.service import GoalService


def get_goal_service(
    db: Session = Depends(get_db),
) -> GoalService:
    """
    Dependency provider for GoalService.
    """

    return GoalService(
        repository=GoalRepository(db),
        db=db,
    )