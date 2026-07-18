"""
User repository.

Provides data access operations for User entities.

This repository intentionally contains only persistence logic.
Business rules belong in the service layer.
"""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security.roles import UserRole
from app.models.user import User


class UserRepository:
    """
    Repository for user persistence.
    """

    def __init__(self, session: AsyncSession) -> None:
        """
        Initialize the repository with an active async session.
        """
        self.session = session

    async def get_by_id(self, user_id: int) -> User | None:
        """
        Retrieve a user by primary key.
        """
        stmt = select(User).where(User.id == user_id)

        result = await self.session.execute(stmt)

        return result.scalar_one_or_none()

    async def get_by_email(self, email: str) -> User | None:
        """
        Retrieve a user by email address.
        """
        stmt = select(User).where(User.email == email)

        result = await self.session.execute(stmt)

        return result.scalar_one_or_none()

    async def exists_by_email(self, email: str) -> bool:
        """
        Determine whether a user already exists.
        """
        return await self.get_by_email(email) is not None

    async def create(
        self,
        *,
        email: str,
        hashed_password: str,
        full_name: str,
        role: UserRole = UserRole.USER,
        is_active: bool = True,
        is_superuser: bool = False,
    ) -> User:
        """
        Create and persist a new user.
        """
        user = User(
            email=email,
            hashed_password=hashed_password,
            full_name=full_name,
            role=role,
            is_active=is_active,
            is_superuser=is_superuser,
        )

        self.session.add(user)

        await self.session.commit()

        await self.session.refresh(user)

        return user

    async def update_password(
        self,
        user: User,
        hashed_password: str,
    ) -> User:
        """
        Update a user's password hash.
        """
        user.hashed_password = hashed_password

        await self.session.commit()

        await self.session.refresh(user)

        return user

    async def commit(self) -> None:
        """
        Commit the current transaction.
        """
        await self.session.commit()

    async def rollback(self) -> None:
        """
        Roll back the current transaction.
        """
        await self.session.rollback()

    async def refresh(self, user: User) -> None:
        """
        Refresh a user from the database.
        """
        await self.session.refresh(user)
