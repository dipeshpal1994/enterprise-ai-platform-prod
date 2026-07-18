"""
Authentication service interface.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from app.models.user import User


class AuthServiceInterface(ABC):
    """
    Contract for authentication use cases.
    """

    @abstractmethod
    async def register(
        self,
        *,
        email: str,
        password: str,
        full_name: str,
    ) -> User:
        """
        Register a user and return the persisted account.
        """

    @abstractmethod
    async def authenticate(
        self,
        *,
        email: str,
        password: str,
    ) -> tuple[str, str]:
        """
        Authenticate credentials and return access and refresh tokens.
        """

    @abstractmethod
    async def refresh_access_token(
        self,
        refresh_token: str,
    ) -> str:
        """
        Exchange a refresh token for a new access token.
        """
