"""
Kafka publisher abstraction.
"""

from __future__ import annotations

from typing import Protocol


class EventPublisher(Protocol):
    """
    Protocol for event publishers.
    """

    async def publish(
        self,
        *,
        topic: str,
        key: str,
        payload: dict[str, object],
    ) -> None:
        """
        Publish an event.
        """


class NoopEventPublisher:
    """
    Development publisher used until Kafka is connected.
    """

    async def publish(
        self,
        *,
        topic: str,
        key: str,
        payload: dict[str, object],
    ) -> None:
        """
        Accept an event without sending it to an external broker.
        """
