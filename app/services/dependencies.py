"""
Service dependency providers.

Provides FastAPI dependency factories for application services.
"""

from __future__ import annotations

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db_session
from app.repositories.agent_repository import AgentRepository
from app.repositories.document_repository import DocumentRepository
from app.repositories.event_repository import EventRepository
from app.repositories.job_repository import JobRepository
from app.repositories.project_repository import ProjectRepository
from app.repositories.user_repository import UserRepository
from app.services.agent_service import AgentService
from app.services.auth_service import AuthService
from app.services.document_service import DocumentService
from app.services.job_service import JobService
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


def get_agent_service(
    session: AsyncSession = Depends(get_db_session),
) -> AgentService:
    """
    Return an AgentService instance.
    """
    return AgentService(
        AgentRepository(session),
        ProjectRepository(session),
    )


def get_document_service(
    session: AsyncSession = Depends(get_db_session),
) -> DocumentService:
    """
    Return a DocumentService instance.
    """
    return DocumentService(
        DocumentRepository(session),
        ProjectRepository(session),
        JobRepository(session),
        EventRepository(session),
    )


def get_job_service(
    session: AsyncSession = Depends(get_db_session),
) -> JobService:
    """
    Return a JobService instance.
    """
    return JobService(
        JobRepository(session),
        ProjectRepository(session),
        EventRepository(session),
    )


__all__ = [
    "get_agent_service",
    "get_auth_service",
    "get_document_service",
    "get_job_service",
    "get_user_service",
    "get_project_service",
]
