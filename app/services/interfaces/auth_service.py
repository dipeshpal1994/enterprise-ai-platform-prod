"""
Authentication service interface.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from app.models.user import User


class AuthServiceInterface(ABC):
    @abstractmethod
    async def register(
        self,
        *,
        email: str,
        password: str,
        full_name: str,
    ) -> User: ...

    @abstractmethod
    async def authenticate(
        self,
        *,
        email: str,
        password: str,
    ) -> tuple[str, str]: ...

    @abstractmethod
    async def refresh_access_token(
        self,
        refresh_token: str,
    ) -> str: ...
