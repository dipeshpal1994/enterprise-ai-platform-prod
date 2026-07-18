"""
Background job endpoints.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, Query

from app.core.security.permissions import require_user
from app.models.user import User
from app.schemas.job import JobListResponse, JobResponse
from app.services.dependencies import get_job_service
from app.services.job_service import JobService

router = APIRouter(
    prefix="/jobs",
    tags=["Jobs"],
)


@router.get(
    "",
    response_model=JobListResponse,
)
async def list_jobs(
    project_id: int = Query(description="Project identifier."),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    current_user: User = Depends(require_user),  # noqa: B008
    service: JobService = Depends(get_job_service),  # noqa: B008
) -> JobListResponse:
    """
    List background jobs for a project.
    """

    jobs, total = await service.list_jobs(
        owner_id=current_user.id,
        project_id=project_id,
        page=page,
        page_size=page_size,
    )

    return JobListResponse(
        items=[JobResponse.model_validate(job) for job in jobs],
        total=total,
        page=page,
        page_size=page_size,
    )


@router.get(
    "/{job_id}",
    response_model=JobResponse,
)
async def get_job(
    job_id: int,
    current_user: User = Depends(require_user),  # noqa: B008
    service: JobService = Depends(get_job_service),  # noqa: B008
) -> JobResponse:
    """
    Retrieve a background job.
    """

    job = await service.get_job(
        owner_id=current_user.id,
        job_id=job_id,
    )

    return JobResponse.model_validate(job)
