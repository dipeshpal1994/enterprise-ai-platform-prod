"""
Project API tests.
"""

from __future__ import annotations

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_create_project(
    client: AsyncClient,
    access_token: str,
):
    response = await client.post(
        "/api/v1/projects",
        headers={
            "Authorization": f"Bearer {access_token}",
        },
        json={
            "name": "Enterprise AI",
            "description": "AI Platform",
        },
    )

    assert response.status_code == 201


@pytest.mark.asyncio
async def test_list_projects(
    client: AsyncClient,
    access_token: str,
):
    response = await client.get(
        "/api/v1/projects",
        headers={
            "Authorization": f"Bearer {access_token}",
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert "items" in body
    assert "total" in body


@pytest.mark.asyncio
async def test_filter_projects(
    client: AsyncClient,
    access_token: str,
):
    response = await client.get(
        "/api/v1/projects?search=Enterprise",
        headers={
            "Authorization": f"Bearer {access_token}",
        },
    )

    assert response.status_code == 200


@pytest.mark.asyncio
async def test_requires_authentication(
    client: AsyncClient,
):
    response = await client.get("/api/v1/projects")

    assert response.status_code == 401


@pytest.mark.asyncio
async def test_regular_user_cannot_list_all_projects(
    client: AsyncClient,
    access_token: str,
):
    response = await client.get(
        "/api/v1/projects/admin/all",
        headers={
            "Authorization": f"Bearer {access_token}",
        },
    )

    assert response.status_code == 403


@pytest.mark.asyncio
async def test_admin_can_list_all_projects(
    client: AsyncClient,
    admin_access_token: str,
    test_project,
):
    response = await client.get(
        "/api/v1/projects/admin/all",
        headers={
            "Authorization": f"Bearer {admin_access_token}",
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert body["total"] >= 1
    assert any(project["id"] == test_project.id for project in body["items"])


@pytest.mark.asyncio
async def test_admin_can_delete_project(
    client: AsyncClient,
    admin_access_token: str,
    test_project,
):
    response = await client.delete(
        f"/api/v1/projects/{test_project.id}",
        headers={
            "Authorization": f"Bearer {admin_access_token}",
        },
    )

    assert response.status_code == 204
