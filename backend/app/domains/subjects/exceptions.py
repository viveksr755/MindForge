from http import HTTPStatus

from app.shared.exceptions import MindForgeException


class SubjectAlreadyExistsError(MindForgeException):
    """
    Raised when a subject with the same name
    already exists for the user.
    """

    def __init__(
        self,
        message: str = "Subject already exists.",
    ) -> None:
        super().__init__(
            message=message,
            status_code=HTTPStatus.CONFLICT,
        )


class SubjectNotFoundError(MindForgeException):
    """
    Raised when the requested subject does not exist.
    """

    def __init__(
        self,
        message: str = "Subject not found.",
    ) -> None:
        super().__init__(
            message=message,
            status_code=HTTPStatus.NOT_FOUND,
        )


class SubjectHasStudySessionsError(MindForgeException):
    """
    Raised when attempting to delete a subject
    that still has study sessions.
    """

    def __init__(
        self,
        message: str = (
            "Cannot delete a subject that contains study sessions."
        ),
    ) -> None:
        super().__init__(
            message=message,
            status_code=HTTPStatus.CONFLICT,
        )