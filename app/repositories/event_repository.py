"""
Platform event repository.
"""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.enums import EventType
from app.models.platform_event import PlatformEvent


class EventRepository:
    """
    Repository for durable platform events.
    """

    def __init__(
        self,
        session: AsyncSession,
    ) -> None:
        """
        Initialize the repository with an active async session.
        """
        self.session = session

    async def create(
        self,
        *,
        event_type: EventType,
        topic: str,
        aggregate_id: str,
        payload: dict[str, object],
    ) -> PlatformEvent:
        """
        Create a platform event.
        """

        event = PlatformEvent(
            event_type=event_type,
            topic=topic,
            aggregate_id=aggregate_id,
            payload=payload,
        )

        self.session.add(event)
        await self.session.commit()
        await self.session.refresh(event)

        return event

    async def list_unprocessed(
        self,
        *,
        limit: int = 100,
    ) -> list[PlatformEvent]:
        """
        Retrieve unprocessed events.
        """

        result = await self.session.execute(
            select(PlatformEvent)
            .where(PlatformEvent.processed.is_(False))
            .order_by(PlatformEvent.created_at)
            .limit(limit)
        )

        return list(result.scalars().all())

    async def mark_processed(
        self,
        event: PlatformEvent,
    ) -> PlatformEvent:
        """
        Mark an event as processed.
        """

        event.processed = True
        await self.session.commit()
        await self.session.refresh(event)

        return event
