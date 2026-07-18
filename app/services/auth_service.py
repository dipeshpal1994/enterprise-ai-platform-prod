"""
Authentication service.

Contains the business logic for user registration,
authentication, and token generation.
"""

from __future__ import annotations

from app.core.exceptions import (
    InvalidCredentialsError,
    InvalidRefreshTokenError,
    UserInactiveError,
    UserNotFoundError,
)
from app.core.logging import get_logger
from app.core.security.hashing import password_hasher
from app.core.security.jwt import jwt_manager
from app.core.security.password_validator import password_validator
from app.core.security.refresh_token import refresh_token_manager
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.services.base import BaseService
from app.services.validators import UserValidator

logger = get_logger(__name__)


class AuthService(BaseService[UserRepository]):
    """
    Authentication business logic.
    """

    def __init__(
        self,
        repository: UserRepository,
    ) -> None:
        """
        Initialize authentication workflows with the user repository.
        """
        super().__init__(repository)

    async def register(
        self,
        *,
        email: str,
        password: str,
        full_name: str,
    ) -> User:
        """
        Register a new user.
        """

        email = email.strip().lower()
        full_name = full_name.strip()

        password_validator.validate(password)

        existing_user = await self._repository.get_by_email(email)

        UserValidator.ensure_unique(existing_user)

        hashed_password = password_hasher.hash(password)

        try:
            user = await self._repository.create(
                email=email,
                hashed_password=hashed_password,
                full_name=full_name,
            )

            logger.info(
                "User registered.",
                email=email,
                user_id=user.id,
            )

            return user

        except Exception:
            await self._repository.rollback()
            raise

    async def authenticate(
        self,
        *,
        email: str,
        password: str,
    ) -> tuple[str, str]:
        """
        Authenticate a user.
        """

        email = email.strip().lower()

        user = await self._repository.get_by_email(email)

        if user is None:
            logger.warning(
                "Authentication failed.",
                email=email,
            )
            raise InvalidCredentialsError(
                "Invalid email or password.",
            )

        if not password_hasher.verify(
            password,
            user.hashed_password,
        ):
            logger.warning(
                "Authentication failed.",
                email=email,
            )
            raise InvalidCredentialsError(
                "Invalid email or password.",
            )

        if not user.is_active:
            raise UserInactiveError(
                "User account is disabled.",
            )

        access_token = jwt_manager.create_access_token(
            subject=str(user.id),
        )

        refresh_token = refresh_token_manager.create_refresh_token(
            subject=str(user.id),
        )

        logger.info(
            "User authenticated.",
            user_id=user.id,
        )

        return access_token, refresh_token

    async def refresh_access_token(
        self,
        refresh_token: str,
    ) -> str:
        """
        Generate a new access token from a refresh token.
        """

        payload = refresh_token_manager.decode_refresh_token(
            refresh_token,
        )

        subject = refresh_token_manager.get_subject(payload)

        if subject is None:
            raise InvalidRefreshTokenError(
                "Invalid refresh token.",
            )

        user = await self._repository.get_by_id(
            int(subject),
        )

        if user is None:
            raise UserNotFoundError(
                "User not found.",
            )

        if not user.is_active:
            raise UserInactiveError(
                "User account is disabled.",
            )

        access_token = jwt_manager.create_access_token(
            subject=str(user.id),
        )

        logger.info(
            "Access token refreshed.",
            user_id=user.id,
        )

        return access_token

    async def get_user(
        self,
        user_id: int,
    ) -> User | None:
        """
        Retrieve a user by identifier.
        """

        return await self._repository.get_by_id(user_id)
