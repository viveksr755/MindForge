from http import HTTPStatus

from app.shared.exceptions import MindForgeException

from http import HTTPStatus

from app.shared.exceptions import MindForgeException


class InvalidCredentialsError(MindForgeException):
    def __init__(self):
        super().__init__(
            message="Invalid username or password",
            status_code=HTTPStatus.UNAUTHORIZED,
        )


class UserAlreadyExistsError(MindForgeException):
    def __init__(self, message: str):
        super().__init__(
            message=message,
            status_code=HTTPStatus.CONFLICT,
        )


class InactiveUserError(MindForgeException):
    def __init__(self):
        super().__init__(
            message="User account is inactive",
            status_code=HTTPStatus.FORBIDDEN,
        )


class InvalidRefreshTokenError(MindForgeException):
    def __init__(self):
        super().__init__(
            message="Invalid or expired refresh token",
            status_code=HTTPStatus.UNAUTHORIZED,
        )