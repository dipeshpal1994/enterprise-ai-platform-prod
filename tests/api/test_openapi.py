"""
OpenAPI API contract tests.
"""

from __future__ import annotations

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_openapi_contains_phase_1_routes(
    client: AsyncClient,
):
    response = await client.get("/openapi.json")

    assert response.status_code == 200

    paths = response.json()["paths"]

    expected_paths = {
        "/api/v1/auth/register",
        "/api/v1/auth/token",
        "/api/v1/auth/me",
        "/api/v1/projects",
        "/api/v1/projects/{project_id}",
        "/api/v1/agents",
        "/api/v1/agents/{agent_id}",
        "/api/v1/agents/{agent_id}/execute",
        "/api/v1/documents",
        "/api/v1/documents/search",
        "/api/v1/jobs",
        "/api/v1/jobs/{job_id}",
        "/api/v1/health",
    }

    assert expected_paths.issubset(paths.keys())
