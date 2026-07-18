"""
User exceptions.
"""

from app.core.exceptions.base import AppException


class UserNotFoundException(AppException):
    status_code = 404
    message = "User not found."

    def __init__(self) -> None:
        super().__init__(
            self.message,
        )


class UserAlreadyExistsException(AppException):
    status_code = 409
    message = "Email already registered."

    def __init__(self) -> None:
        super().__init__(
            self.message,
        )


class InactiveUserException(AppException):
    status_code = 403
    message = "Inactive user."

    def __init__(self) -> None:
        super().__init__(
            self.message,
        )
