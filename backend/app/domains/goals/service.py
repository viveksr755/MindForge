from __future__ import annotations

from uuid import UUID

from sqlalchemy.orm import Session

from app.domains.goals.exceptions import (
    GoalAlreadyExistsError,
    GoalNotFoundError,
)
from app.domains.goals.model import Goal
from app.domains.goals.repository import GoalRepository
from app.domains.goals.schema import (
    CreateGoalRequest,
    UpdateGoalRequest,
)


class GoalService:
    """
    Business logic for Goals.

    Responsibilities
    ----------------
    • Create Goal
    • Get Goal
    • List Goals
    • Update Goal
    • Delete Goal

    The Service owns all transactions.
    """

    def __init__(
        self,
        repository: GoalRepository,
        db: Session,
    ) -> None:

        self.repository = repository
        self.db = db

    # ==========================================================
    # Create Goal
    # ==========================================================

    def create_goal(
        self,
        *,
        user_id: UUID,
        request: CreateGoalRequest,
    ) -> Goal:

        existing = self.repository.get_by_type(
            user_id=user_id,
            goal_type=request.goal_type,
        )

        if existing is not None:
            raise GoalAlreadyExistsError()

        goal = Goal(
            user_id=user_id,
            name=request.name,
            goal_type=request.goal_type,
            target_minutes=request.target_minutes,
            is_active=True,
        )

        goal = self.repository.create(
            goal
        )

        self.db.commit()
        self.db.refresh(goal)

        return goal

    # ==========================================================
    # Get Goal
    # ==========================================================

    def get_goal(
        self,
        *,
        user_id: UUID,
        goal_id: UUID,
    ) -> Goal:

        goal = self.repository.get_by_id(
            goal_id
        )

        if goal is None:
            raise GoalNotFoundError()

        if goal.user_id != user_id:
            raise GoalNotFoundError()

        return goal

    # ==========================================================
    # List Goals
    # ==========================================================

    def list_goals(
        self,
        user_id: UUID,
    ) -> list[Goal]:

        return self.repository.list_goals(
            user_id
        )

        # ==========================================================
    # Update Goal
    # ==========================================================

    def update_goal(
        self,
        *,
        user_id: UUID,
        goal_id: UUID,
        request: UpdateGoalRequest,
    ) -> Goal:

        goal = self.repository.get_by_id(
            goal_id
        )

        if goal is None:
            raise GoalNotFoundError()

        if goal.user_id != user_id:
            raise GoalNotFoundError()

        if request.name is not None:
            goal.name = request.name

        if request.target_minutes is not None:
            goal.target_minutes = (
                request.target_minutes
            )

        if request.is_active is not None:
            goal.is_active = (
                request.is_active
            )

        self.repository.save()

        self.db.commit()
        self.db.refresh(goal)

        return goal

    # ==========================================================
    # Delete Goal
    # ==========================================================

    def delete_goal(
        self,
        *,
        user_id: UUID,
        goal_id: UUID,
    ) -> None:

        goal = self.repository.get_by_id(
            goal_id
        )

        if goal is None:
            raise GoalNotFoundError()

        if goal.user_id != user_id:
            raise GoalNotFoundError()

        self.repository.delete(
            goal
        )

        self.db.commit()