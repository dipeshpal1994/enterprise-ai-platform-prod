"""
Document API tests.
"""

from __future__ import annotations

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_ingest_document(
    client: AsyncClient,
    access_token: str,
    test_project,
):
    response = await client.post(
        "/api/v1/documents",
        headers={"Authorization": f"Bearer {access_token}"},
        json={
            "project_id": test_project.id,
            "title": "RAG Notes",
            "source": "api-test",
            "content": "Retrieval augmented generation uses chunks and embeddings.",
        },
    )

    assert response.status_code == 201

    body = response.json()

    assert body["document"]["status"] == "INDEXED"
    assert body["job_id"] is not None


@pytest.mark.asyncio
async def test_search_documents(
    client: AsyncClient,
    access_token: str,
    test_project,
):
    await client.post(
        "/api/v1/documents",
        headers={"Authorization": f"Bearer {access_token}"},
        json={
            "project_id": test_project.id,
            "title": "Search Notes",
            "source": "api-test",
            "content": "Semantic search uses embeddings over document chunks.",
        },
    )

    response = await client.post(
        "/api/v1/documents/search",
        headers={"Authorization": f"Bearer {access_token}"},
        json={
            "project_id": test_project.id,
            "query": "semantic embeddings",
            "top_k": 3,
        },
    )

    assert response.status_code == 200
    assert response.json()["results"]


@pytest.mark.asyncio
async def test_documents_require_authentication(
    client: AsyncClient,
    test_project,
):
    response = await client.get(f"/api/v1/documents?project_id={test_project.id}")

    assert response.status_code == 401
