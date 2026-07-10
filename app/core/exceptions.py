"""
Application exception definitions.

Custom application exceptions should inherit from AppException.
"""

from http import HTTPStatus


class AppException(Exception):
    """
    Base application exception.
    """

    def __init__(
        self,
        message: str,
        status_code: int = HTTPStatus.BAD_REQUEST,
    ) -> None:
        self.message = message
        self.status_code = status_code
        super().__init__(message)
