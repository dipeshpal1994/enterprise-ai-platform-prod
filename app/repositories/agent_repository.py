"""
Agent repository.

Provides persistence operations for AI agents.
"""

from __future__ import annotations

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.enums import AgentStatus, AgentType
from app.models.ai_agent import AIAgent


class AgentRepository:
    """
    Repository for AI agents.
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
        agent_id: int,
    ) -> AIAgent | None:
        """
        Retrieve an agent by ID.
        """
        stmt = select(AIAgent).where(AIAgent.id == agent_id)

        result = await self.session.execute(stmt)

        return result.scalar_one_or_none()

    async def list_by_project(
        self,
        *,
        project_id: int,
        page: int,
        page_size: int,
    ) -> tuple[list[AIAgent], int]:
        """
        Retrieve agents for a project with pagination.
        """

        stmt = (
            select(AIAgent)
            .where(AIAgent.project_id == project_id)
            .order_by(AIAgent.created_at.desc())
            .offset((page - 1) * page_size)
            .limit(page_size)
        )

        count_stmt = (
            select(func.count()).select_from(AIAgent).where(AIAgent.project_id == project_id)
        )

        total = await self.session.scalar(count_stmt)

        result = await self.session.execute(stmt)

        return (
            list(result.scalars().all()),
            total or 0,
        )

    async def exists(
        self,
        *,
        project_id: int,
        name: str,
    ) -> bool:
        """
        Determine whether an agent name already exists in a project.
        """

        stmt = select(AIAgent).where(AIAgent.project_id == project_id).where(AIAgent.name == name)

        result = await self.session.execute(stmt)

        return result.scalar_one_or_none() is not None

    async def create(
        self,
        *,
        project_id: int,
        name: str,
        description: str | None,
        agent_type: AgentType,
        system_prompt: str | None,
        configuration: dict[str, object],
        status: AgentStatus = AgentStatus.DRAFT,
    ) -> AIAgent:
        """
        Create a new AI agent.
        """

        agent = AIAgent(
            project_id=project_id,
            name=name,
            description=description,
            agent_type=agent_type,
            status=status,
            system_prompt=system_prompt,
            configuration=configuration,
        )

        self.session.add(agent)

        await self.session.commit()

        await self.session.refresh(agent)

        return agent

    async def update(
        self,
        agent: AIAgent,
    ) -> AIAgent:
        """
        Persist changes to an existing agent.
        """

        await self.session.commit()

        await self.session.refresh(agent)

        return agent

    async def delete(
        self,
        agent: AIAgent,
    ) -> None:
        """
        Delete an agent.
        """

        await self.session.delete(agent)

        await self.session.commit()

    async def rollback(self) -> None:
        """
        Roll back the current transaction.
        """
        await self.session.rollback()
