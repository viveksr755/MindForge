from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.domains.auth.dependencies import get_current_user
from app.domains.auth.exceptions import (
    InvalidCredentialsError,
    InactiveUserError,
    UserAlreadyExistsError,
)
from app.domains.auth.schemas import (
    LoginRequest,
    LogoutRequest,
    RefreshRequest,
    RegisterRequest,
    TokenResponse,
    UserResponse,
)
from app.domains.auth.service import AuthenticationService
from app.domains.users.models import User
from app.domains.users.repository import UserRepository
from app.domains.sessions.repository import UserSessionRepository
from app.domains.auth.session_manager import SessionManager

router = APIRouter()


def get_auth_service(
    db: Session = Depends(get_db),
) -> AuthenticationService:

    session_repository = UserSessionRepository(db)

    session_manager = SessionManager(
        repository=session_repository,
    )

    return AuthenticationService(
        db=db,
        user_repository=UserRepository(db),
        session_manager=session_manager,
    )

@router.post(
    "/register",
    response_model=TokenResponse,
    status_code=status.HTTP_201_CREATED,
)
def register(
    request: RegisterRequest,
    service: AuthenticationService = Depends(get_auth_service),
):
    try:
        return service.register(request)

    except UserAlreadyExistsError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc),
        )


@router.post(
    "/login",
    response_model=TokenResponse,
)
def login(
    request: LoginRequest,
    service: AuthenticationService = Depends(get_auth_service),
):
    try:
        return service.login(request)

    except InvalidCredentialsError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
        )

    except InactiveUserError:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is inactive",
        )


@router.post(
    "/refresh",
    response_model=TokenResponse,
)
def refresh(
    request: RefreshRequest,
    service: AuthenticationService = Depends(get_auth_service),
):
    return service.refresh(request)

@router.get(
    "/me",
    response_model=UserResponse,
)
def me(
    current_user: User = Depends(get_current_user),
):
    return current_user


@router.post(
    "/logout",
    status_code=status.HTTP_204_NO_CONTENT,
)
def logout(
    request: LogoutRequest,
    service: AuthenticationService = Depends(get_auth_service),
):

    service.logout(
        request.refresh_token
    )


@router.post(
    "/logout-all",
    status_code=status.HTTP_204_NO_CONTENT,
)
def logout_all(
    current_user: User = Depends(get_current_user),
    service: AuthenticationService = Depends(get_auth_service),
):

    service.logout_all(
        current_user.id
    )

@router.get(
    "/sessions",
)
def get_sessions(
    current_user: User = Depends(get_current_user),
    service: AuthenticationService = Depends(get_auth_service),
):

    return service.get_active_sessions(
        current_user.id
    )