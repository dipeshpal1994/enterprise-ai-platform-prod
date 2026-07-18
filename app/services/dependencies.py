"""
Service dependency providers.

Provides FastAPI dependency factories for application services.
"""

from __future__ import annotations

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db_session
from app.repositories.project_repository import ProjectRepository
from app.repositories.user_repository import UserRepository
from app.services.auth_service import AuthService
from app.services.project_service import ProjectService
from app.services.user_service import UserService


def get_auth_service(
    session: AsyncSession = Depends(get_db_session),
) -> AuthService:
    """
    Return an AuthService instance.
    """
    return AuthService(
        UserRepository(session),
    )


def get_user_service(
    session: AsyncSession = Depends(get_db_session),
) -> UserService:
    """
    Return a UserService instance.
    """
    return UserService(
        UserRepository(session),
    )


def get_project_service(
    session: AsyncSession = Depends(get_db_session),
) -> ProjectService:
    """
    Return a ProjectService instance.
    """
    return ProjectService(
        ProjectRepository(session),
    )


__all__ = [
    "get_auth_service",
    "get_user_service",
    "get_project_service",
]
