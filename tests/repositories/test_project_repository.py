"""
Project repository tests.
"""

from __future__ import annotations

import pytest

from app.repositories.project_repository import ProjectRepository


@pytest.mark.asyncio
async def test_create_project(db_session, test_user):
    repository = ProjectRepository(db_session)

    project = await repository.create(
        owner_id=test_user.id,
        name="Enterprise AI",
        description="Platform",
    )

    assert project.id is not None
    assert project.name == "Enterprise AI"
    assert project.owner_id == test_user.id


@pytest.mark.asyncio
async def test_get_project(db_session, test_project):
    repository = ProjectRepository(db_session)

    project = await repository.get_by_id(test_project.id)

    assert project is not None
    assert project.id == test_project.id


@pytest.mark.asyncio
async def test_list_projects(
    db_session,
    test_user,
    test_project,
):
    repository = ProjectRepository(db_session)

    projects, total = await repository.list_by_owner(
        owner_id=test_user.id,
        search=None,
        status=None,
        page=1,
        page_size=20,
    )

    assert total >= 1
    assert len(projects) >= 1


@pytest.mark.asyncio
async def test_list_all_projects(
    db_session,
    test_project,
):
    repository = ProjectRepository(db_session)

    projects, total = await repository.list_all(
        page=1,
        page_size=20,
    )

    assert total >= 1
    assert any(project.id == test_project.id for project in projects)
