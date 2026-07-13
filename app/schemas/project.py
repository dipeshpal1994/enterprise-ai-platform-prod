"""
Project API schemas.
"""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.core.enums import ProjectStatus
from app.schemas.pagination import PaginatedResponse


class ProjectListResponse(PaginatedResponse):
    """
    Paginated list of projects.
    """

    items: list[ProjectResponse]


class ProjectCreate(BaseModel):
    """Create project request."""

    name: str = Field(min_length=3, max_length=255)
    description: str | None = None


class ProjectUpdate(BaseModel):
    """Update project request."""

    name: str | None = Field(default=None, min_length=3, max_length=255)
    description: str | None = None
    status: ProjectStatus | None = None


class ProjectResponse(BaseModel):
    """Project response."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None
    status: ProjectStatus
    owner_id: int
    created_at: datetime
    updated_at: datetime
