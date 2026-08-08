from http import HTTPStatus

from app.shared.exceptions import MindForgeException


class GoalAlreadyExistsError(
    MindForgeException,
):
    def __init__(self):

        super().__init__(
            message="A goal with this type already exists.",
            status_code=HTTPStatus.CONFLICT,
        )


class GoalNotFoundError(
    MindForgeException,
):
    def __init__(self):

        super().__init__(
            message="Goal not found.",
            status_code=HTTPStatus.NOT_FOUND,
        )