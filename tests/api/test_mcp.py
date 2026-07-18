"""
MCP API tests.
"""

from __future__ import annotations

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_list_mcp_tools(
    client: AsyncClient,
    access_token: str,
):
    response = await client.get(
        "/api/v1/mcp/tools",
        headers={"Authorization": f"Bearer {access_token}"},
    )

    assert response.status_code == 200
    assert {tool["name"] for tool in response.json()} == {"health", "time"}


@pytest.mark.asyncio
async def test_call_mcp_tool(
    client: AsyncClient,
    access_token: str,
):
    response = await client.post(
        "/api/v1/mcp/tools/call",
        headers={"Authorization": f"Bearer {access_token}"},
        json={
            "name": "health",
            "arguments": {"source": "test"},
        },
    )

    assert response.status_code == 200
    assert response.json()["result"]["status"] == "ok"
