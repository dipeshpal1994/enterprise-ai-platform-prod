"""
User exceptions.
"""

from app.core.exceptions.base import AppException


class UserNotFoundException(AppException):
    """
    Raised when a user cannot be found.
    """

    status_code = 404
    message = "User not found."

    def __init__(self) -> None:
        """
        Initialize the not-found exception.
        """
        super().__init__(
            self.message,
        )


class UserAlreadyExistsException(AppException):
    """
    Raised when a user email is already registered.
    """

    status_code = 409
    message = "Email already registered."

    def __init__(self) -> None:
        """
        Initialize the duplicate-user exception.
        """
        super().__init__(
            self.message,
        )


class InactiveUserException(AppException):
    """
    Raised when an inactive user attempts a protected workflow.
    """

    status_code = 403
    message = "Inactive user."

    def __init__(self) -> None:
        """
        Initialize the inactive-user exception.
        """
        super().__init__(
            self.message,
        )
