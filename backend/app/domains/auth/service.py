from __future__ import annotations
from uuid import UUID
from click import UUID


from sqlalchemy.orm import Session

from app.domains.auth.exceptions import (
    InactiveUserError,
    InvalidCredentialsError,
    InvalidRefreshTokenError,
    UserAlreadyExistsError,
)
from app.domains.auth.password import password_hasher
from app.domains.auth.schemas import (
    LoginRequest,
    RefreshRequest,
    RegisterRequest,
    TokenResponse,
)
from app.domains.auth.session_manager import SessionManager
from app.domains.users.models import User
from app.domains.users.repository import UserRepository


class AuthenticationService:
    """
    Orchestrates authentication.

    Responsibilities
    ----------------
    • Register
    • Login
    • Refresh
    • Logout
    • Logout All

    This service owns transactions.

    SessionManager owns refresh-token lifecycle.

    UserRepository owns User persistence.
    """

    def __init__(
        self,
        *,
        db: Session,
        user_repository: UserRepository,
        session_manager: SessionManager,
    ) -> None:

        self.db = db
        self.user_repository = user_repository
        self.session_manager = session_manager

    # ==========================================================
    # Register
    # ==========================================================

    def register(
    self,
    request: RegisterRequest,
) -> TokenResponse:

        if self.user_repository.exists_by_email(
            request.email
        ):
            raise UserAlreadyExistsError(
                "Email already exists."
            )

        if self.user_repository.get_by_username(
            request.username
        ):
            raise UserAlreadyExistsError(
                "Username already exists."
            )

        user = User(
            username=request.username,
            email=request.email,
            password_hash=password_hasher.hash(
                request.password
            ),
        )

        user = self.user_repository.create(user)

        access_token, refresh_token = (
            self.session_manager.create_session(
                user_id=user.id,
                remember_me=False,
            )
        )

        self.db.commit()

        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
        )

        # ==========================================================
        # Login
        # ==========================================================

    def login(
        self,
        request: LoginRequest,
    ) -> TokenResponse:

        user = self.user_repository.get_by_username(
            request.username
        )

        if user is None:
            raise InvalidCredentialsError()

        if not password_hasher.verify(
            request.password,
            user.password_hash,
        ):
            raise InvalidCredentialsError()

        if not user.is_active:
            raise InactiveUserError()

        access_token, refresh_token = (
            self.session_manager.create_session(
                user_id=user.id,
                remember_me=request.remember_me,
            )
        )

        self.db.commit()

        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
        )

    # ==========================================================
    # Refresh
    # ==========================================================

    def refresh(
        self,
        request: RefreshRequest,
    ) -> TokenResponse:

        session = self.session_manager.validate_refresh_token(
            request.refresh_token
        )

        access_token, refresh_token = (
            self.session_manager.rotate_refresh_token(
                session
            )
        )

        self.db.flush()

        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
        )

    # ==========================================================
    # Logout
    # ==========================================================

    def logout(
        self,
        refresh_token: str,
    ) -> None:

        self.session_manager.logout(
            refresh_token
        )

        self.db.flush()

    # ==========================================================
    # Logout All Devices
    # ==========================================================

    def logout_all(
        self,
        user_id: UUID,
    ) -> int:

        count = self.session_manager.logout_all(
            user_id
        )

        self.db.flush()

        return count

    # ==========================================================
    # Active Sessions
    # ==========================================================

    def get_active_sessions(
        self,
        user_id: str,
    ):

        return self.session_manager.get_active_sessions(
            user_id
        )

    # ==========================================================
    # Utility
    # ==========================================================

    

def get_user(
    self,
    user_id: UUID,
) -> User:

    user = self.user_repository.get_by_id(user_id)

    if user is None:
        raise InvalidCredentialsError()

    if not user.is_active:
        raise InactiveUserError()

    return user