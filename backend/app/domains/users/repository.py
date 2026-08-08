from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.domains.users.models import User


class UserRepository:
    """
    Handles all database operations for User entities.
    """

    def __init__(self, session: Session) -> None:
        self.session = session

    

    def get_by_id(self, user_id: UUID) -> User | None:
        stmt = select(User).where(User.id == user_id)
        return self.session.scalar(stmt)

    def get_by_username(self, username: str) -> User | None:
        stmt = select(User).where(User.username == username)
        return self.session.scalar(stmt)

    def get_by_email(self, email: str) -> User | None:
        stmt = select(User).where(User.email == email)
        return self.session.scalar(stmt)

    def exists_by_email(self, email: str) -> bool:
        return self.get_by_email(email) is not None

    def create(self, user: User) -> User:
        self.session.add(user)
        self.session.flush()
        self.session.refresh(user)
        return user