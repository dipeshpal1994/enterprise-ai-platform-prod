"""
User exceptions.
"""

from app.core.exceptions import AppException


class UserNotFoundException(AppException):
    def __init__(self) -> None:
        super().__init__(
            "User not found.",
        )


class UserAlreadyExistsException(AppException):
    def __init__(self) -> None:
        super().__init__(
            "Email already registered.",
        )


class InactiveUserException(AppException):
    def __init__(self) -> None:
        super().__init__(
            "Inactive user.",
        )
