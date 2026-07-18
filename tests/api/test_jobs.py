"""
Background job API tests.
"""

from __future__ import annotations

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_list_jobs_after_document_ingestion(
    client: AsyncClient,
    access_token: str,
    test_project,
):
    await client.post(
        "/api/v1/documents",
        headers={"Authorization": f"Bearer {access_token}"},
        json={
            "project_id": test_project.id,
            "title": "Job Notes",
            "source": "api-test",
            "content": "Document ingestion creates a background job.",
        },
    )

    response = await client.get(
        f"/api/v1/jobs?project_id={test_project.id}",
        headers={"Authorization": f"Bearer {access_token}"},
    )

    assert response.status_code == 200
    assert response.json()["total"] >= 1


@pytest.mark.asyncio
async def test_jobs_require_authentication(
    client: AsyncClient,
    test_project,
):
    response = await client.get(f"/api/v1/jobs?project_id={test_project.id}")

    assert response.status_code == 401
