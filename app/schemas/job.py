"""
Background job API schemas.
"""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.core.enums import JobStatus, JobType
from app.schemas.pagination import PaginatedResponse


class JobResponse(BaseModel):
    """
    Background job response.
    """

    model_config = ConfigDict(from_attributes=True)

    id: int
    job_type: JobType
    status: JobStatus
    project_id: int | None
    payload: dict[str, object]
    result: dict[str, object] | None
    error_message: str | None
    attempts: int
    correlation_id: str | None
    created_at: datetime
    updated_at: datetime


class JobListResponse(PaginatedResponse):
    """
    Paginated background job list.
    """

    items: list[JobResponse]
