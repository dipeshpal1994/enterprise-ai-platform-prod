"""
User service.

Contains business logic related to user management.

Authentication concerns (login, registration, JWT issuance) belong in
AuthenticationService.
"""

from __future__ import annotations

from app.core.logging import get_logger
from app.core.security.hashing import password_hasher
from app.core.security.password_validator import password_validator
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.services.base import BaseService

logger = get_logger(__name__)


class UserService(BaseService[UserRepository]):
    """
    User management service.
    """

    def __init__(
        self,
        repository: UserRepository,
    ) -> None:
        """
        Initialize user workflows with the user repository.
        """
        super().__init__(repository)

    async def get_user(
        self,
        user_id: int,
    ) -> User | None:
        """
        Retrieve a user by ID.
        """
        return await self._repository.get_by_id(user_id)

    async def get_user_by_email(
        self,
        email: str,
    ) -> User | None:
        """
        Retrieve a user by email.
        """
        return await self._repository.get_by_email(
            email.strip().lower(),
        )

    async def change_password(
        self,
        *,
        user: User,
        new_password: str,
    ) -> User:
        """
        Change a user's password.
        """

        password_validator.validate(new_password)

        hashed_password = password_hasher.hash(new_password)

        updated_user = await self._repository.update_password(
            user,
            hashed_password,
        )

        logger.info(
            "User password updated.",
            user_id=user.id,
        )

        return updated_user

    async def activate_user(
        self,
        user: User,
    ) -> User:
        """
        Activate a user account.
        """

        if user.is_active:
            return user

        user.is_active = True

        await self._repository.commit()
        await self._repository.refresh(user)

        logger.info(
            "User activated.",
            user_id=user.id,
        )

        return user

    async def deactivate_user(
        self,
        user: User,
    ) -> User:
        """
        Deactivate a user account.
        """

        if not user.is_active:
            return user

        user.is_active = False

        await self._repository.commit()
        await self._repository.refresh(user)

        logger.info(
            "User deactivated.",
            user_id=user.id,
        )

        return user

    async def grant_superuser(
        self,
        user: User,
    ) -> User:
        """
        Grant superuser privileges.
        """

        if user.is_superuser:
            return user

        user.is_superuser = True

        await self._repository.commit()
        await self._repository.refresh(user)

        logger.info(
            "Superuser granted.",
            user_id=user.id,
        )

        return user

    async def revoke_superuser(
        self,
        user: User,
    ) -> User:
        """
        Revoke superuser privileges.
        """

        if not user.is_superuser:
            return user

        user.is_superuser = False

        await self._repository.commit()
        await self._repository.refresh(user)

        logger.info(
            "Superuser revoked.",
            user_id=user.id,
        )

        return user
