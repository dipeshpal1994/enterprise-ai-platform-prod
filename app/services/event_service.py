"""
Platform event service.
"""

from __future__ import annotations

from app.core.enums import EventType
from app.models.platform_event import PlatformEvent
from app.repositories.event_repository import EventRepository
from app.services.base import BaseService


class EventService(BaseService[EventRepository]):
    """
    Business logic for durable platform events.
    """

    async def publish(
        self,
        *,
        event_type: EventType,
        topic: str,
        aggregate_id: str,
        payload: dict[str, object],
    ) -> PlatformEvent:
        """
        Store an event for future Kafka publication.
        """

        return await self._repository.create(
            event_type=event_type,
            topic=topic,
            aggregate_id=aggregate_id,
            payload=payload,
        )

    async def list_unprocessed(
        self,
        *,
        limit: int = 100,
    ) -> list[PlatformEvent]:
        """
        List events not yet processed by a publisher.
        """

        return await self._repository.list_unprocessed(limit=limit)

    async def mark_processed(
        self,
        event: PlatformEvent,
    ) -> PlatformEvent:
        """
        Mark an event as processed.
        """

        return await self._repository.mark_processed(event)
