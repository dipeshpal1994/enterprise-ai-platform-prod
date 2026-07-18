"""
Project service interface.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from app.core.enums import ProjectStatus
from app.models.ai_project import AIProject


class ProjectServiceInterface(ABC):
    """
    Contract for project use cases.
    """

    @abstractmethod
    async def create_project(
        self,
        *,
        owner_id: int,
        name: str,
        description: str | None,
    ) -> AIProject:
        """
        Create a project for an owner.
        """

    @abstractmethod
    async def list_projects(
        self,
        *,
        owner_id: int,
        search: str | None,
        status: ProjectStatus | None,
        page: int,
        page_size: int,
    ) -> tuple[list[AIProject], int]:
        """
        List projects for an owner with filtering and pagination.
        """
