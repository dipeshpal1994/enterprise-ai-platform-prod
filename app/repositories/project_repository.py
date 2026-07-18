"""
Project repository.

Provides persistence operations for AI projects.

Business logic belongs in the service layer.
"""

from __future__ import annotations

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.enums import ProjectStatus
from app.models.ai_project import AIProject


class ProjectRepository:
    """
    Repository for AI projects.
    """

    def __init__(
        self,
        session: AsyncSession,
    ) -> None:
        """
        Initialize the repository with an active async session.
        """
        self.session = session

    async def get_by_id(
        self,
        project_id: int,
    ) -> AIProject | None:
        """
        Retrieve a project by ID.
        """
        stmt = select(AIProject).where(AIProject.id == project_id)

        result = await self.session.execute(stmt)

        return result.scalar_one_or_none()

    async def list_by_owner(
        self,
        *,
        owner_id: int,
        search: str | None,
        status: ProjectStatus | None,
        page: int,
        page_size: int,
    ) -> tuple[list[AIProject], int]:
        """
        Retrieve projects with filtering and pagination.
        """

        stmt = select(AIProject).where(AIProject.owner_id == owner_id)

        count_stmt = (
            select(func.count()).select_from(AIProject).where(AIProject.owner_id == owner_id)
        )

        if search:
            pattern = f"%{search.strip()}%"

            stmt = stmt.where(
                AIProject.name.ilike(pattern),
            )

            count_stmt = count_stmt.where(
                AIProject.name.ilike(pattern),
            )

        if status is not None:
            stmt = stmt.where(
                AIProject.status == status,
            )

            count_stmt = count_stmt.where(
                AIProject.status == status,
            )

        stmt = (
            stmt.order_by(AIProject.created_at.desc())
            .offset((page - 1) * page_size)
            .limit(page_size)
        )

        total = await self.session.scalar(count_stmt)

        result = await self.session.execute(stmt)

        return (
            list(result.scalars().all()),
            total or 0,
        )

    async def list_all(
        self,
        *,
        page: int,
        page_size: int,
    ) -> tuple[list[AIProject], int]:
        """
        Retrieve all projects with pagination.
        """

        stmt = (
            select(AIProject)
            .order_by(AIProject.created_at.desc())
            .offset((page - 1) * page_size)
            .limit(page_size)
        )

        count_stmt = select(func.count()).select_from(AIProject)

        total = await self.session.scalar(count_stmt)

        result = await self.session.execute(stmt)

        return (
            list(result.scalars().all()),
            total or 0,
        )

    async def create(
        self,
        *,
        name: str,
        description: str | None,
        owner_id: int,
        status: ProjectStatus = ProjectStatus.DRAFT,
    ) -> AIProject:
        """
        Create a new project.
        """

        project = AIProject(
            name=name,
            description=description,
            owner_id=owner_id,
            status=status,
        )

        self.session.add(project)

        await self.session.commit()

        await self.session.refresh(project)

        return project

    async def update(
        self,
        project: AIProject,
    ) -> AIProject:
        """
        Persist changes to an existing project.
        """

        await self.session.commit()

        await self.session.refresh(project)

        return project

    async def delete(
        self,
        project: AIProject,
    ) -> None:
        """
        Delete a project.
        """

        await self.session.delete(project)

        await self.session.commit()

    async def exists(
        self,
        *,
        owner_id: int,
        name: str,
    ) -> bool:
        """
        Determine whether a project with the given name
        already exists for the owner.
        """

        stmt = select(AIProject).where(AIProject.owner_id == owner_id).where(AIProject.name == name)

        result = await self.session.execute(stmt)

        return result.scalar_one_or_none() is not None

    async def commit(self) -> None:
        """
        Commit the transaction.
        """
        await self.session.commit()

    async def rollback(self) -> None:
        """
        Roll back the transaction.
        """
        await self.session.rollback()

    async def refresh(
        self,
        project: AIProject,
    ) -> None:
        """
        Refresh the ORM object.
        """
        await self.session.refresh(project)
