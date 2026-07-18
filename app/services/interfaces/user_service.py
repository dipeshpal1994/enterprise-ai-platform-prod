"""
User service interface.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from app.models.user import User


class UserServiceInterface(ABC):
    """
    Contract for user management use cases.
    """

    @abstractmethod
    async def get_user(
        self,
        user_id: int,
    ) -> User:
        """
        Return a user by identifier.
        """

    @abstractmethod
    async def update_user(
        self,
        user: User,
        **kwargs: Any,
    ) -> User:
        """
        Apply user updates and return the persisted account.
        """
