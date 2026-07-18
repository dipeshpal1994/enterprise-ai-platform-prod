"""
Background job repository.
"""

from __future__ import annotations

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.enums import JobStatus, JobType
from app.models.background_job import BackgroundJob


class JobRepository:
    """
    Repository for background jobs.
    """

    def __init__(
        self,
        session: AsyncSession,
    ) -> None:
        """
        Initialize the repository with an active async session.
        """
        self.session = session

    async def get_by_id(
        self,
        job_id: int,
    ) -> BackgroundJob | None:
        """
        Retrieve a job by ID.
        """

        result = await self.session.execute(select(BackgroundJob).where(BackgroundJob.id == job_id))

        return result.scalar_one_or_none()

    async def list_by_project(
        self,
        *,
        project_id: int,
        page: int,
        page_size: int,
    ) -> tuple[list[BackgroundJob], int]:
        """
        Retrieve project jobs with pagination.
        """

        stmt = (
            select(BackgroundJob)
            .where(BackgroundJob.project_id == project_id)
            .order_by(BackgroundJob.created_at.desc())
            .offset((page - 1) * page_size)
            .limit(page_size)
        )
        count_stmt = (
            select(func.count())
            .select_from(BackgroundJob)
            .where(BackgroundJob.project_id == project_id)
        )

        total = await self.session.scalar(count_stmt)
        result = await self.session.execute(stmt)

        return list(result.scalars().all()), total or 0

    async def create(
        self,
        *,
        job_type: JobType,
        project_id: int | None,
        payload: dict[str, object],
        correlation_id: str | None = None,
    ) -> BackgroundJob:
        """
        Create a background job.
        """

        job = BackgroundJob(
            job_type=job_type,
            project_id=project_id,
            payload=payload,
            correlation_id=correlation_id,
        )

        self.session.add(job)
        await self.session.commit()
        await self.session.refresh(job)

        return job

    async def update_status(
        self,
        job: BackgroundJob,
        *,
        status: JobStatus,
        result: dict[str, object] | None = None,
        error_message: str | None = None,
    ) -> BackgroundJob:
        """
        Update job status and outcome fields.
        """

        job.status = status
        job.result = result
        job.error_message = error_message

        await self.session.commit()
        await self.session.refresh(job)

        return job
