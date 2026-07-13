"""
User service interface.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from app.models.user import User


class UserServiceInterface(ABC):
    @abstractmethod
    async def get_user(
        self,
        user_id: int,
    ) -> User: ...

    from typing import Any

    @abstractmethod
    async def update_user(
        self,
        user: User,
        **kwargs: Any,
    ) -> User: ...
