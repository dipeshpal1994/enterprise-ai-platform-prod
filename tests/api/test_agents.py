"""
Agent API tests.
"""

from __future__ import annotations

import pytest
from httpx import AsyncClient

from app.core.enums import AgentStatus


@pytest.mark.asyncio
async def test_create_agent(
    client: AsyncClient,
    access_token: str,
    test_project,
):
    response = await client.post(
        "/api/v1/agents",
        headers={
            "Authorization": f"Bearer {access_token}",
        },
        json={
            "project_id": test_project.id,
            "name": "Research Assistant",
            "description": "Answers enterprise questions.",
            "agent_type": "ASSISTANT",
            "system_prompt": "You are a helpful assistant.",
            "configuration": {
                "temperature": 0.2,
            },
        },
    )

    assert response.status_code == 201

    body = response.json()

    assert body["project_id"] == test_project.id
    assert body["name"] == "Research Assistant"
    assert body["status"] == "DRAFT"


@pytest.mark.asyncio
async def test_list_agents(
    client: AsyncClient,
    access_token: str,
    test_project,
    test_agent,
):
    response = await client.get(
        f"/api/v1/agents?project_id={test_project.id}",
        headers={
            "Authorization": f"Bearer {access_token}",
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert body["total"] >= 1
    assert any(agent["id"] == test_agent.id for agent in body["items"])


@pytest.mark.asyncio
async def test_get_agent(
    client: AsyncClient,
    access_token: str,
    test_agent,
):
    response = await client.get(
        f"/api/v1/agents/{test_agent.id}",
        headers={
            "Authorization": f"Bearer {access_token}",
        },
    )

    assert response.status_code == 200

    assert response.json()["id"] == test_agent.id


@pytest.mark.asyncio
async def test_update_agent(
    client: AsyncClient,
    access_token: str,
    test_agent,
):
    response = await client.put(
        f"/api/v1/agents/{test_agent.id}",
        headers={
            "Authorization": f"Bearer {access_token}",
        },
        json={
            "name": "Updated Agent",
            "status": "ACTIVE",
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert body["name"] == "Updated Agent"
    assert body["status"] == "ACTIVE"


@pytest.mark.asyncio
async def test_execute_agent(
    client: AsyncClient,
    access_token: str,
    test_agent,
):
    await client.put(
        f"/api/v1/agents/{test_agent.id}",
        headers={
            "Authorization": f"Bearer {access_token}",
        },
        json={
            "status": AgentStatus.ACTIVE.value,
        },
    )

    response = await client.post(
        f"/api/v1/agents/{test_agent.id}/execute",
        headers={
            "Authorization": f"Bearer {access_token}",
        },
        json={
            "input": "Summarize the project.",
            "context": {
                "source": "api-test",
            },
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert body["agent_id"] == test_agent.id
    assert body["execution_id"]
    assert "LangGraph orchestration" in body["output"]


@pytest.mark.asyncio
async def test_delete_agent(
    client: AsyncClient,
    access_token: str,
    test_agent,
):
    response = await client.delete(
        f"/api/v1/agents/{test_agent.id}",
        headers={
            "Authorization": f"Bearer {access_token}",
        },
    )

    assert response.status_code == 204


@pytest.mark.asyncio
async def test_agents_require_authentication(
    client: AsyncClient,
    test_project,
):
    response = await client.get(
        f"/api/v1/agents?project_id={test_project.id}",
    )

    assert response.status_code == 401


@pytest.mark.asyncio
async def test_non_owner_cannot_access_agent(
    client: AsyncClient,
    other_access_token: str,
    test_agent,
):
    response = await client.get(
        f"/api/v1/agents/{test_agent.id}",
        headers={
            "Authorization": f"Bearer {other_access_token}",
        },
    )

    assert response.status_code == 403
