from http import HTTPStatus

from app.shared.exceptions import MindForgeException


class ReminderNotFoundError(
    MindForgeException,
):
    """
    Raised when the requested reminder
    does not exist or does not belong
    to the current user.
    """

    def __init__(self):

        super().__init__(
            message="Reminder not found.",
            status_code=HTTPStatus.NOT_FOUND,
        )