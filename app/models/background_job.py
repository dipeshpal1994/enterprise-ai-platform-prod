"""
Background job ORM model.
"""

from __future__ import annotations

from sqlalchemy import JSON, Enum, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.enums import JobStatus, JobType
from app.db import BaseModel


class BackgroundJob(BaseModel):
    """
    Background job entity.
    """

    __tablename__ = "background_jobs"

    job_type: Mapped[JobType] = mapped_column(
        Enum(JobType, name="job_type", native_enum=True),
        nullable=False,
        index=True,
    )
    status: Mapped[JobStatus] = mapped_column(
        Enum(JobStatus, name="job_status", native_enum=True),
        nullable=False,
        default=JobStatus.PENDING,
        server_default=JobStatus.PENDING.value,
        index=True,
    )
    project_id: Mapped[int | None] = mapped_column(
        ForeignKey("ai_projects.id", ondelete="CASCADE"),
        nullable=True,
        index=True,
    )
    payload: Mapped[dict[str, object]] = mapped_column(JSON, nullable=False, default=dict)
    result: Mapped[dict[str, object] | None] = mapped_column(JSON, nullable=True)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)
    attempts: Mapped[int] = mapped_column(nullable=False, default=0, server_default="0")
    correlation_id: Mapped[str | None] = mapped_column(String(255), nullable=True, index=True)
