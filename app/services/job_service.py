"""
Background job service.
"""

from __future__ import annotations

from app.core.enums import EventType, JobStatus, JobType
from app.core.exceptions import JobAccessDeniedException, JobNotFoundException
from app.core.logging import get_logger
from app.models.background_job import BackgroundJob
from app.repositories.event_repository import EventRepository
from app.repositories.job_repository import JobRepository
from app.repositories.project_repository import ProjectRepository
from app.services.base import BaseService
from app.services.event_service import EventService

logger = get_logger(__name__)


class JobService(BaseService[JobRepository]):
    """
    Business logic for background jobs.
    """

    def __init__(
        self,
        repository: JobRepository,
        project_repository: ProjectRepository,
        event_repository: EventRepository,
    ) -> None:
        """
        Initialize job workflows with project access and event dependencies.
        """
        super().__init__(repository)
        self._project_repository = project_repository
        self._events = EventService(event_repository)

    async def create_job(
        self,
        *,
        job_type: JobType,
        project_id: int | None,
        payload: dict[str, object],
        correlation_id: str | None = None,
    ) -> BackgroundJob:
        """
        Create a background job and durable event.
        """

        job = await self._repository.create(
            job_type=job_type,
            project_id=project_id,
            payload=payload,
            correlation_id=correlation_id,
        )

        await self._events.publish(
            event_type=EventType.JOB_CREATED,
            topic="jobs",
            aggregate_id=str(job.id),
            payload={
                "job_id": job.id,
                "job_type": job.job_type.value,
                "project_id": job.project_id,
            },
        )

        logger.info(
            "Background job created.",
            job_id=job.id,
            job_type=job.job_type.value,
            project_id=job.project_id,
        )

        return job

    async def get_job(
        self,
        *,
        job_id: int,
        owner_id: int,
    ) -> BackgroundJob:
        """
        Retrieve a job accessible to a user.
        """

        job = await self._repository.get_by_id(job_id)

        if job is None:
            raise JobNotFoundException()

        if job.project_id is not None:
            project = await self._project_repository.get_by_id(job.project_id)

            if project is None or project.owner_id != owner_id:
                raise JobAccessDeniedException()

        return job

    async def list_jobs(
        self,
        *,
        project_id: int,
        owner_id: int,
        page: int,
        page_size: int,
    ) -> tuple[list[BackgroundJob], int]:
        """
        List jobs for a project owned by the user.
        """

        project = await self._project_repository.get_by_id(project_id)

        if project is None or project.owner_id != owner_id:
            raise JobAccessDeniedException()

        return await self._repository.list_by_project(
            project_id=project_id,
            page=page,
            page_size=page_size,
        )

    async def mark_succeeded(
        self,
        *,
        job_id: int,
        result: dict[str, object],
    ) -> BackgroundJob:
        """
        Mark a job as succeeded.
        """

        job = await self._require_job(job_id)

        updated = await self._repository.update_status(
            job,
            status=JobStatus.SUCCEEDED,
            result=result,
        )

        await self._events.publish(
            event_type=EventType.JOB_SUCCEEDED,
            topic="jobs",
            aggregate_id=str(job.id),
            payload={"job_id": job.id},
        )

        return updated

    async def _require_job(
        self,
        job_id: int,
    ) -> BackgroundJob:
        """
        Return a job or raise the domain not-found exception.
        """
        job = await self._repository.get_by_id(job_id)

        if job is None:
            raise JobNotFoundException()

        return job
