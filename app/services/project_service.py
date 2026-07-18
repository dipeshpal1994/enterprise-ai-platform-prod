"""
Project service.

Contains the business logic for AI projects.
"""

from __future__ import annotations

from app.core.enums import ProjectStatus
from app.core.exceptions import (
    DuplicateProjectException,
    ProjectAccessDeniedException,
    ProjectNotFoundException,
)
from app.core.logging import get_logger
from app.models.ai_project import AIProject
from app.repositories.project_repository import ProjectRepository
from app.services.base import BaseService

logger = get_logger(__name__)


class ProjectService(BaseService[ProjectRepository]):
    """
    Business logic for AI projects.
    """

    def __init__(
        self,
        repository: ProjectRepository,
    ) -> None:
        """
        Initialize project workflows with the project repository.
        """
        super().__init__(repository)

    async def create_project(
        self,
        *,
        owner_id: int,
        name: str,
        description: str | None,
    ) -> AIProject:
        """
        Create a new AI project.
        """

        name = name.strip()

        if not name:
            raise ValueError("Project name cannot be empty.")

        if await self._repository.exists(
            owner_id=owner_id,
            name=name,
        ):
            raise DuplicateProjectException(name)

        try:
            project = await self._repository.create(
                owner_id=owner_id,
                name=name,
                description=description,
                status=ProjectStatus.DRAFT,
            )

            logger.info(
                "Project created.",
                project_id=project.id,
                owner_id=owner_id,
            )

            return project
        except Exception:
            await self._repository.rollback()
            raise

    async def get_project(
        self,
        *,
        project_id: int,
        owner_id: int,
    ) -> AIProject:
        """
        Retrieve a project owned by the user.
        """

        project = await self._repository.get_by_id(project_id)

        if project is None:
            raise ProjectNotFoundException()

        if project.owner_id != owner_id:
            raise ProjectAccessDeniedException()

        return project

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
        List projects.
        """

        return await self._repository.list_by_owner(
            owner_id=owner_id,
            search=search,
            status=status,
            page=page,
            page_size=page_size,
        )

    async def list_all_projects(
        self,
        *,
        page: int,
        page_size: int,
    ) -> tuple[list[AIProject], int]:
        """
        List all projects for administrator workflows.
        """

        return await self._repository.list_all(
            page=page,
            page_size=page_size,
        )

    async def update_project(
        self,
        *,
        project_id: int,
        owner_id: int,
        name: str | None = None,
        description: str | None = None,
        status: ProjectStatus | None = None,
    ) -> AIProject:
        """
        Update a project.
        """

        project = await self.get_project(
            project_id=project_id,
            owner_id=owner_id,
        )

        if name is not None:
            cleaned_name = name.strip()

            if not cleaned_name:
                raise ValueError("Project name cannot be empty.")

            if cleaned_name != project.name and await self._repository.exists(
                owner_id=owner_id,
                name=cleaned_name,
            ):
                raise DuplicateProjectException(cleaned_name)

            project.name = cleaned_name

        if description is not None:
            project.description = description

        if status is not None:
            project.status = status

        updated_project = await self._repository.update(project)

        logger.info(
            "Project updated.",
            project_id=updated_project.id,
        )

        return updated_project

    async def delete_project(
        self,
        *,
        project_id: int,
        owner_id: int,
    ) -> None:
        """
        Delete a project.
        """

        project = await self.get_project(
            project_id=project_id,
            owner_id=owner_id,
        )

        await self._repository.delete(project)

        logger.info(
            "Project deleted.",
            project_id=project.id,
            owner_id=owner_id,
        )

    async def delete_project_as_admin(
        self,
        *,
        project_id: int,
    ) -> None:
        """
        Delete any project through an administrator workflow.
        """

        project = await self._repository.get_by_id(project_id)

        if project is None:
            raise ProjectNotFoundException()

        await self._repository.delete(project)

        logger.info(
            "Project deleted by administrator.",
            project_id=project.id,
            owner_id=project.owner_id,
        )
