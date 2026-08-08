from http import HTTPStatus

from app.shared.exceptions import MindForgeException


class StudySessionAlreadyRunningError(
    MindForgeException,
):
    def __init__(self):

        super().__init__(
            message="A study session is already running.",
            status_code=HTTPStatus.CONFLICT,
        )


class NoRunningStudySessionError(
    MindForgeException,
):
    def __init__(self):

        super().__init__(
            message="No active study session found.",
            status_code=HTTPStatus.NOT_FOUND,
        )


class StudySessionNotFoundError(
    MindForgeException,
):
    def __init__(self):

        super().__init__(
            message="Study session not found.",
            status_code=HTTPStatus.NOT_FOUND,
        )


class StudySessionAlreadyPausedError(
    MindForgeException,
):
    def __init__(self):

        super().__init__(
            message="Study session is already paused.",
            status_code=HTTPStatus.CONFLICT,
        )


class StudySessionNotPausedError(
    MindForgeException,
):
    def __init__(self):

        super().__init__(
            message="Study session is not paused.",
            status_code=HTTPStatus.CONFLICT,
        )


class StudySessionAlreadyCompletedError(
    MindForgeException,
):
    def __init__(self):

        super().__init__(
            message="Study session has already been completed.",
            status_code=HTTPStatus.CONFLICT,
        )