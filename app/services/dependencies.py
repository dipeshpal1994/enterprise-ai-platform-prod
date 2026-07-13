"""
Service dependency providers.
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
    Authentication service dependency.
    """
    repository = UserRepository(session)
    return AuthService(repository)


def get_user_service(
    session: AsyncSession = Depends(get_db_session),
) -> UserService:
    """
    User service dependency.
    """
    repository = UserRepository(session)
    return UserService(repository)


def get_project_service(
    session: AsyncSession = Depends(get_db_session),
) -> ProjectService:
    """
    Project service dependency.
    """
    repository = ProjectRepository(session)
    return ProjectService(repository)
