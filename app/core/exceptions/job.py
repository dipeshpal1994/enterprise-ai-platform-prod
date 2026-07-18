"""
Background job exceptions.
"""

from app.core.exceptions.base import AppException


class JobNotFoundException(AppException):
    """
    Raised when a background job cannot be found.
    """

    status_code = 404
    message = "Background job not found."

    def __init__(self) -> None:
        """
        Initialize the not-found exception.
        """
        super().__init__(self.message)


class JobAccessDeniedException(AppException):
    """
    Raised when a user cannot access a background job.
    """

    status_code = 403
    message = "You do not have access to this background job."

    def __init__(self) -> None:
        """
        Initialize the access-denied exception.
        """
        super().__init__(self.message)
