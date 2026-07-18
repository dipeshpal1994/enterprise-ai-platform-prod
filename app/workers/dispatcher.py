"""
Background worker dispatcher.
"""

from __future__ import annotations

from collections.abc import Awaitable, Callable

from app.models.background_job import BackgroundJob

TaskHandler = Callable[[BackgroundJob], Awaitable[dict[str, object]]]


class BackgroundTaskDispatcher:
    """
    Registers and dispatches background job handlers.
    """

    def __init__(self) -> None:
        """
        Initialize an empty handler registry.
        """
        self._handlers: dict[str, TaskHandler] = {}

    def register(
        self,
        job_type: str,
        handler: TaskHandler,
    ) -> None:
        """
        Register a handler for a job type.
        """

        self._handlers[job_type] = handler

    async def dispatch(
        self,
        job: BackgroundJob,
    ) -> dict[str, object]:
        """
        Dispatch a job to its registered handler.
        """

        handler = self._handlers.get(job.job_type.value)

        if handler is None:
            return {
                "handled": False,
                "reason": "No handler registered.",
            }

        return await handler(job)
