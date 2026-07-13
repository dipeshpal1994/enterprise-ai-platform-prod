"""
Project endpoints.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, status

from app.core.security.dependencies import get_current_active_user
from app.models.user import User
from app.schemas.project import (
    ProjectCreate,
    ProjectResponse,
    ProjectUpdate,
)

router = APIRouter(
    prefix="/projects",
    tags=["Projects"],
)


@router.post(
    "",
    response_model=ProjectResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_project(
    request: ProjectCreate,
    current_user: User = Depends(get_current_active_user),  # noqa: B008
) -> ProjectResponse:
    """
    Create a new AI project.
    """
    raise NotImplementedError


@router.get(
    "",
    response_model=list[ProjectResponse],
)
async def list_projects(
    current_user: User = Depends(get_current_active_user),  # noqa: B008
) -> list[ProjectResponse]:
    """
    List projects.
    """
    raise NotImplementedError


@router.get(
    "/{project_id}",
    response_model=ProjectResponse,
)
async def get_project(
    project_id: int,
    current_user: User = Depends(get_current_active_user),  # noqa: B008
) -> ProjectResponse:
    """
    Retrieve a project.
    """
    raise NotImplementedError


@router.put(
    "/{project_id}",
    response_model=ProjectResponse,
)
async def update_project(
    project_id: int,
    request: ProjectUpdate,
    current_user: User = Depends(get_current_active_user),  # noqa: B008
) -> ProjectResponse:
    """
    Update a project.
    """
    raise NotImplementedError


@router.delete(
    "/{project_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_project(
    project_id: int,
    current_user: User = Depends(get_current_active_user),  # noqa: B008
) -> None:
    """
    Delete a project.
    """
    raise NotImplementedError
