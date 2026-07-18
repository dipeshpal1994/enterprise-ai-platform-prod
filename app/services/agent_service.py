"""
Agent service.

Contains business logic for AI agents.
"""

from __future__ import annotations

from app.agents import AgentSupervisor, AgentWorkflowResult
from app.core.enums import AgentStatus, AgentType
from app.core.exceptions import (
    AgentAccessDeniedException,
    AgentNotExecutableException,
    AgentNotFoundException,
    DuplicateAgentException,
    ProjectAccessDeniedException,
    ProjectNotFoundException,
)
from app.core.logging import get_logger
from app.models.ai_agent import AIAgent
from app.repositories.agent_repository import AgentRepository
from app.repositories.project_repository import ProjectRepository
from app.services.base import BaseService

logger = get_logger(__name__)


class AgentService(BaseService[AgentRepository]):
    """
    Business logic for AI agents.
    """

    def __init__(
        self,
        repository: AgentRepository,
        project_repository: ProjectRepository,
        supervisor: AgentSupervisor | None = None,
    ) -> None:
        """
        Initialize agent workflows with persistence and execution dependencies.
        """
        super().__init__(repository)
        self._project_repository = project_repository
        self._supervisor = supervisor or AgentSupervisor()

    async def create_agent(
        self,
        *,
        owner_id: int,
        project_id: int,
        name: str,
        description: str | None,
        agent_type: AgentType,
        system_prompt: str | None,
        configuration: dict[str, object],
    ) -> AIAgent:
        """
        Create a new AI agent within a project owned by the user.
        """

        await self._ensure_project_owner(
            project_id=project_id,
            owner_id=owner_id,
        )

        name = name.strip()

        if not name:
            raise ValueError("Agent name cannot be empty.")

        if await self._repository.exists(
            project_id=project_id,
            name=name,
        ):
            raise DuplicateAgentException(name)

        try:
            agent = await self._repository.create(
                project_id=project_id,
                name=name,
                description=description,
                agent_type=agent_type,
                system_prompt=system_prompt,
                configuration=configuration,
                status=AgentStatus.DRAFT,
            )

            logger.info(
                "Agent created.",
                agent_id=agent.id,
                project_id=project_id,
                owner_id=owner_id,
            )

            return agent
        except Exception:
            await self._repository.rollback()
            raise

    async def get_agent(
        self,
        *,
        agent_id: int,
        owner_id: int,
    ) -> AIAgent:
        """
        Retrieve an agent accessible to the user.
        """

        agent = await self._repository.get_by_id(agent_id)

        if agent is None:
            raise AgentNotFoundException()

        try:
            await self._ensure_project_owner(
                project_id=agent.project_id,
                owner_id=owner_id,
            )
        except ProjectAccessDeniedException as exc:
            raise AgentAccessDeniedException() from exc

        return agent

    async def list_agents(
        self,
        *,
        project_id: int,
        owner_id: int,
        page: int,
        page_size: int,
    ) -> tuple[list[AIAgent], int]:
        """
        List agents for a project owned by the user.
        """

        await self._ensure_project_owner(
            project_id=project_id,
            owner_id=owner_id,
        )

        return await self._repository.list_by_project(
            project_id=project_id,
            page=page,
            page_size=page_size,
        )

    async def update_agent(
        self,
        *,
        agent_id: int,
        owner_id: int,
        name: str | None = None,
        description: str | None = None,
        agent_type: AgentType | None = None,
        status: AgentStatus | None = None,
        system_prompt: str | None = None,
        configuration: dict[str, object] | None = None,
    ) -> AIAgent:
        """
        Update an AI agent.
        """

        agent = await self.get_agent(
            agent_id=agent_id,
            owner_id=owner_id,
        )

        if name is not None:
            cleaned_name = name.strip()

            if not cleaned_name:
                raise ValueError("Agent name cannot be empty.")

            if cleaned_name != agent.name and await self._repository.exists(
                project_id=agent.project_id,
                name=cleaned_name,
            ):
                raise DuplicateAgentException(cleaned_name)

            agent.name = cleaned_name

        if description is not None:
            agent.description = description

        if agent_type is not None:
            agent.agent_type = agent_type

        if status is not None:
            agent.status = status

        if system_prompt is not None:
            agent.system_prompt = system_prompt

        if configuration is not None:
            agent.configuration = configuration

        updated_agent = await self._repository.update(agent)

        logger.info(
            "Agent updated.",
            agent_id=updated_agent.id,
            project_id=updated_agent.project_id,
        )

        return updated_agent

    async def delete_agent(
        self,
        *,
        agent_id: int,
        owner_id: int,
    ) -> None:
        """
        Delete an AI agent.
        """

        agent = await self.get_agent(
            agent_id=agent_id,
            owner_id=owner_id,
        )

        await self._repository.delete(agent)

        logger.info(
            "Agent deleted.",
            agent_id=agent.id,
            project_id=agent.project_id,
        )

    async def execute_agent(
        self,
        *,
        agent_id: int,
        owner_id: int,
        input_text: str,
        context: dict[str, object],
    ) -> AgentWorkflowResult:
        """
        Execute an AI agent.
        """

        agent = await self.get_agent(
            agent_id=agent_id,
            owner_id=owner_id,
        )

        if agent.status != AgentStatus.ACTIVE:
            raise AgentNotExecutableException(agent.status.value)

        result = await self._supervisor.execute(
            agent=agent,
            input_text=input_text,
            context=context,
        )

        logger.info(
            "Agent executed.",
            agent_id=agent.id,
            project_id=agent.project_id,
            execution_id=result.execution_id,
        )

        return result

    async def _ensure_project_owner(
        self,
        *,
        project_id: int,
        owner_id: int,
    ) -> None:
        """
        Ensure the project exists and belongs to the user.
        """

        project = await self._project_repository.get_by_id(project_id)

        if project is None:
            raise ProjectNotFoundException()

        if project.owner_id != owner_id:
            raise ProjectAccessDeniedException()
