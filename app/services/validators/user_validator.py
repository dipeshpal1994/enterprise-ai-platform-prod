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
    """
    Reusable user business validation helpers.
    """

    @staticmethod
    def ensure_exists(user: User | None) -> User:
        """
        Return a user or raise when it does not exist.
        """
        if user is None:
            raise UserNotFoundException()

        return user

    @staticmethod
    def ensure_unique(user: User | None) -> None:
        """
        Raise when an existing user conflicts with a requested email.
        """
        if user is not None:
            raise UserAlreadyExistsException()

    @staticmethod
    def ensure_active(user: User) -> None:
        """
        Raise when a user is inactive.
        """
        if not user.is_active:
            raise InactiveUserException()
