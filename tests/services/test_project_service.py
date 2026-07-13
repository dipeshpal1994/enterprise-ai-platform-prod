"""
Project service tests.
"""

from __future__ import annotations

import pytest

from app.repositories.project_repository import ProjectRepository
from app.services.project_service import ProjectService


@pytest.mark.asyncio
async def test_create_project(db_session, test_user):
    repository = ProjectRepository(db_session)
    service = ProjectService(repository)

    project = await service.create_project(
        owner_id=test_user.id,
        name="LLM Platform",
        description="Production AI",
    )

    assert project.owner_id == test_user.id
    assert project.name == "LLM Platform"


@pytest.mark.asyncio
async def test_list_projects(
    db_session,
    test_user,
    test_project,
):
    repository = ProjectRepository(db_session)
    service = ProjectService(repository)

    projects, total = await service.list_projects(
        owner_id=test_user.id,
        search=None,
        status=None,
        page=1,
        page_size=20,
    )

    assert total >= 1
    assert isinstance(projects, list)
