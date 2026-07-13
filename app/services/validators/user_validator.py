"""
User validation helpers.
"""

from __future__ import annotations

from app.core.exceptions import (
    InactiveUserException,
    UserAlreadyExistsException,
    UserNotFoundException,
)
from app.models.user import User


class UserValidator:
    @staticmethod
    def ensure_exists(user: User | None) -> User:
        if user is None:
            raise UserNotFoundException()

        return user

    @staticmethod
    def ensure_unique(user: User | None) -> None:
        if user is not None:
            raise UserAlreadyExistsException()

    @staticmethod
    def ensure_active(user: User) -> None:
        if not user.is_active:
            raise InactiveUserException()
