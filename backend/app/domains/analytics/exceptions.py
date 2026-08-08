from http import HTTPStatus

from app.shared.exceptions import MindForgeException


class AnalyticsDataUnavailableError(MindForgeException):
    def __init__(self):
        super().__init__(
            message="Analytics data is unavailable.",
            status_code=HTTPStatus.SERVICE_UNAVAILABLE,
        )
