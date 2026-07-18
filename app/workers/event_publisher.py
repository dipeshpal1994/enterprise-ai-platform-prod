"""
Durable event publisher worker.
"""

from __future__ import annotations

from app.kafka import EventPublisher, create_event_publisher
from app.models.platform_event import PlatformEvent
from app.services.event_service import EventService


class DurableEventPublisherWorker:
    """
    Publishes unprocessed durable events to the configured event broker.
    """

    def __init__(
        self,
        event_service: EventService,
        publisher: EventPublisher | None = None,
    ) -> None:
        """
        Initialize the worker with durable storage and broker publishing.
        """
        self._events = event_service
        self._publisher = publisher or create_event_publisher()

    async def publish_batch(
        self,
        *,
        limit: int = 100,
    ) -> int:
        """
        Publish a batch of unprocessed events.
        """

        events = await self._events.list_unprocessed(limit=limit)
        published = 0

        for event in events:
            await self._publish_event(event)
            await self._events.mark_processed(event)
            published += 1

        return published

    async def _publish_event(
        self,
        event: PlatformEvent,
    ) -> None:
        """
        Publish a single durable event through the configured publisher.
        """
        await self._publisher.publish(
            topic=event.topic,
            key=event.aggregate_id,
            payload={
                "id": event.id,
                "event_type": event.event_type.value,
                "aggregate_id": event.aggregate_id,
                "payload": event.payload,
            },
        )
