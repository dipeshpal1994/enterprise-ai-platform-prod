"""
Agent repository tests.
"""

from __future__ import annotations

import pytest

from app.core.enums import AgentType
from app.repositories.agent_repository import AgentRepository


@pytest.mark.asyncio
async def test_create_agent(
    db_session,
    test_project,
):
    repository = AgentRepository(db_session)

    agent = await repository.create(
        project_id=test_project.id,
        name="Research Assistant",
        description="Answers questions over enterprise knowledge.",
        agent_type=AgentType.ASSISTANT,
        system_prompt="You are a helpful enterprise assistant.",
        configuration={"temperature": 0.2},
    )

    assert agent.id is not None
    assert agent.project_id == test_project.id
    assert agent.name == "Research Assistant"
    assert agent.configuration["temperature"] == 0.2


@pytest.mark.asyncio
async def test_get_agent_by_id(
    db_session,
    test_agent,
):
    repository = AgentRepository(db_session)

    agent = await repository.get_by_id(test_agent.id)

    assert agent is not None
    assert agent.id == test_agent.id


@pytest.mark.asyncio
async def test_list_agents_by_project(
    db_session,
    test_project,
    test_agent,
):
    repository = AgentRepository(db_session)

    agents, total = await repository.list_by_project(
        project_id=test_project.id,
        page=1,
        page_size=20,
    )

    assert total >= 1
    assert any(agent.id == test_agent.id for agent in agents)
