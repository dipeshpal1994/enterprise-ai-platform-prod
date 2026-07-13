"""
Project endpoints.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.enums import ProjectStatus
from app.core.security.permissions import require_admin, require_user
from app.db.session import get_db_session
from app.models.user import User
from app.repositories.project_repository import ProjectRepository
from app.schemas.project import (
    ProjectCreate,
    ProjectListResponse,
    ProjectResponse,
    ProjectUpdate,
)
from app.services.project_service import ProjectService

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
    current_user: User = Depends(require_user),  # noqa: B008
    session: AsyncSession = Depends(get_db_session),  # noqa: B008
) -> ProjectResponse:
    """
    Create a new AI project.
    """

    repository = ProjectRepository(session)
    service = ProjectService(repository)

    try:
        project = await service.create_project(
            owner_id=current_user.id,
            name=request.name,
            description=request.description,
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc

    return ProjectResponse.model_validate(project)


@router.get(
    "",
    response_model=ProjectListResponse,
)
async def list_projects(
    search: str | None = Query(
        default=None,
        description="Search by project name.",
    ),
    status: ProjectStatus | None = Query(
        default=None,
    ),
    page: int = Query(
        default=1,
        ge=1,
    ),
    page_size: int = Query(
        default=20,
        ge=1,
        le=100,
    ),
    current_user: User = Depends(require_user),  # noqa: B008
    session: AsyncSession = Depends(get_db_session),  # noqa: B008
) -> ProjectListResponse:
    """
    List projects owned by the authenticated user.
    """

    repository = ProjectRepository(session)
    service = ProjectService(repository)

    projects, total = await service.list_projects(
        owner_id=current_user.id,
        search=search,
        status=status,
        page=page,
        page_size=page_size,
    )

    return ProjectListResponse(
        items=[ProjectResponse.model_validate(project) for project in projects],
        total=total,
        page=page,
        page_size=page_size,
    )


@router.get(
    "/{project_id}",
    response_model=ProjectResponse,
)
async def get_project(
    project_id: int,
    current_user: User = Depends(require_user),  # noqa: B008
    session: AsyncSession = Depends(get_db_session),  # noqa: B008
) -> ProjectResponse:
    """
    Retrieve a project.
    """

    repository = ProjectRepository(session)
    service = ProjectService(repository)

    try:
        project = await service.get_project(
            project_id=project_id,
            owner_id=current_user.id,
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc
    except PermissionError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(exc),
        ) from exc

    return ProjectResponse.model_validate(project)


@router.put(
    "/{project_id}",
    response_model=ProjectResponse,
)
async def update_project(
    project_id: int,
    request: ProjectUpdate,
    current_user: User = Depends(require_user),  # noqa: B008
    session: AsyncSession = Depends(get_db_session),  # noqa: B008
) -> ProjectResponse:
    """
    Update a project.
    """

    repository = ProjectRepository(session)
    service = ProjectService(repository)

    try:
        project = await service.update_project(
            project_id=project_id,
            owner_id=current_user.id,
            name=request.name,
            description=request.description,
            status=request.status,
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc
    except PermissionError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(exc),
        ) from exc

    return ProjectResponse.model_validate(project)


@router.delete(
    "/{project_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_project(
    project_id: int,
    current_user: User = Depends(require_admin),  # noqa: B008
    session: AsyncSession = Depends(get_db_session),  # noqa: B008
) -> Response:
    """
    Delete a project.
    """

    repository = ProjectRepository(session)
    service = ProjectService(repository)

    try:
        await service.delete_project(
            project_id=project_id,
            owner_id=current_user.id,
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc
    except PermissionError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(exc),
        ) from exc

    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.get(
    "/admin/all",
    response_model=ProjectListResponse,
)
async def list_all_projects(
    page: int = Query(
        default=1,
        ge=1,
    ),
    page_size: int = Query(
        default=20,
        ge=1,
        le=100,
    ),
    current_user: User = Depends(require_admin),  # noqa: B008
    session: AsyncSession = Depends(get_db_session),  # noqa: B008
) -> ProjectListResponse:
    """
    List all projects (admin only).

    Implementation will be completed in the next task when the
    repository supports querying all projects.
    """

    raise NotImplementedError
