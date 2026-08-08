from __future__ import annotations

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domains.goals.model import (
    Goal,
    GoalType,
)


class GoalRepository:
    """
    Handles persistence operations for Goal.

    Contains ONLY database operations.
    """

    def __init__(
        self,
        db: Session,
    ) -> None:

        self.db = db

    # ==========================================================
    # CREATE
    # ==========================================================

    def create(
        self,
        goal: Goal,
    ) -> Goal:

        self.db.add(goal)
        self.db.flush()
        self.db.refresh(goal)

        return goal

    # ==========================================================
    # READ
    # ==========================================================

    def get_by_id(
        self,
        goal_id: UUID,
    ) -> Goal | None:

        stmt = (
            select(Goal)
            .where(
                Goal.id == goal_id,
            )
        )

        return self.db.scalar(stmt)

    # ----------------------------------------------------------

    def get_by_type(
        self,
        *,
        user_id: UUID,
        goal_type: GoalType,
    ) -> Goal | None:

        stmt = (
            select(Goal)
            .where(
                Goal.user_id == user_id,
                Goal.goal_type == goal_type,
            )
            .limit(1)
        )

        return self.db.scalar(stmt)

    # ----------------------------------------------------------

    def list_goals(
        self,
        user_id: UUID,
    ) -> list[Goal]:

        stmt = (
            select(Goal)
            .where(
                Goal.user_id == user_id,
            )
            .order_by(
                Goal.goal_type,
            )
        )

        return list(
            self.db.scalars(stmt).all()
        )

    # ==========================================================
    # UPDATE
    # ==========================================================

    def save(
        self,
    ) -> None:

        self.db.flush()

    # ==========================================================
    # DELETE
    # ==========================================================

    def delete(
        self,
        goal: Goal,
    ) -> None:

        self.db.delete(goal)
        self.db.flush()