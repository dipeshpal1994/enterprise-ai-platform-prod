"""
Agent service tests.
"""

from __future__ import annotations

import pytest

from app.core.enums import AgentType
from app.core.exceptions import (
    AgentAccessDeniedException,
    DuplicateAgentException,
)
from app.repositories.agent_repository import AgentRepository
from app.repositories.project_repository import ProjectRepository
from app.services.agent_service import AgentService


@pytest.mark.asyncio
async def test_create_agent(
    db_session,
    test_user,
    test_project,
):
    service = AgentService(
        AgentRepository(db_session),
        ProjectRepository(db_session),
    )

    agent = await service.create_agent(
        owner_id=test_user.id,
        project_id=test_project.id,
        name="Research Assistant",
        description="Answers project questions.",
        agent_type=AgentType.ASSISTANT,
        system_prompt="You are a helpful assistant.",
        configuration={"temperature": 0.2},
    )

    assert agent.project_id == test_project.id
    assert agent.name == "Research Assistant"


@pytest.mark.asyncio
async def test_list_agents(
    db_session,
    test_user,
    test_project,
    test_agent,
):
    service = AgentService(
        AgentRepository(db_session),
        ProjectRepository(db_session),
    )

    agents, total = await service.list_agents(
        owner_id=test_user.id,
        project_id=test_project.id,
        page=1,
        page_size=20,
    )

    assert total >= 1
    assert any(agent.id == test_agent.id for agent in agents)


@pytest.mark.asyncio
async def test_create_agent_rejects_duplicate_name(
    db_session,
    test_user,
    test_project,
    test_agent,
):
    service = AgentService(
        AgentRepository(db_session),
        ProjectRepository(db_session),
    )

    with pytest.raises(DuplicateAgentException):
        await service.create_agent(
            owner_id=test_user.id,
            project_id=test_project.id,
            name=test_agent.name,
            description="Duplicate agent.",
            agent_type=AgentType.ASSISTANT,
            system_prompt=None,
            configuration={},
        )


@pytest.mark.asyncio
async def test_get_agent_rejects_non_project_owner(
    db_session,
    other_user,
    test_agent,
):
    service = AgentService(
        AgentRepository(db_session),
        ProjectRepository(db_session),
    )

    with pytest.raises(AgentAccessDeniedException):
        await service.get_agent(
            owner_id=other_user.id,
            agent_id=test_agent.id,
        )
