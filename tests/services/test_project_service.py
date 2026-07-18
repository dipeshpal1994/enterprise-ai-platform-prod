"""
Project service tests.
"""

from __future__ import annotations

import pytest

from app.core.exceptions import (
    DuplicateProjectException,
    ProjectAccessDeniedException,
)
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


@pytest.mark.asyncio
async def test_list_all_projects(
    db_session,
    test_project,
):
    repository = ProjectRepository(db_session)
    service = ProjectService(repository)

    projects, total = await service.list_all_projects(
        page=1,
        page_size=20,
    )

    assert total >= 1
    assert any(project.id == test_project.id for project in projects)


@pytest.mark.asyncio
async def test_create_project_rejects_duplicate_name(
    db_session,
    test_user,
    test_project,
):
    repository = ProjectRepository(db_session)
    service = ProjectService(repository)

    with pytest.raises(DuplicateProjectException):
        await service.create_project(
            owner_id=test_user.id,
            name=test_project.name,
            description="Duplicate project",
        )


@pytest.mark.asyncio
async def test_get_project_rejects_non_owner(
    db_session,
    other_user,
    test_project,
):
    repository = ProjectRepository(db_session)
    service = ProjectService(repository)

    with pytest.raises(ProjectAccessDeniedException):
        await service.get_project(
            project_id=test_project.id,
            owner_id=other_user.id,
        )
