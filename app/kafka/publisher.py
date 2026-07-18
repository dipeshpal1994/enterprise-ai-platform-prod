"""
Kafka publisher adapters.
"""

from __future__ import annotations

import importlib
import json
from typing import Any, Protocol

from app.core.config import settings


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

    async def close(self) -> None:
        """
        Release publisher resources.
        """


class KafkaEventPublisher:
    """
    aiokafka-backed event publisher.
    """

    def __init__(
        self,
        bootstrap_servers: str,
    ) -> None:
        """
        Initialize the lazy Kafka producer.
        """
        aiokafka = importlib.import_module("aiokafka")
        self._producer: Any = aiokafka.AIOKafkaProducer(
            bootstrap_servers=bootstrap_servers,
            value_serializer=lambda value: json.dumps(value).encode("utf-8"),
            key_serializer=lambda value: value.encode("utf-8"),
        )
        self._started = False

    async def _start(self) -> None:
        """
        Start the producer once before the first publish.
        """
        if not self._started:
            await self._producer.start()
            self._started = True

    async def publish(
        self,
        *,
        topic: str,
        key: str,
        payload: dict[str, object],
    ) -> None:
        """
        Publish an event to Kafka.
        """

        await self._start()
        await self._producer.send_and_wait(
            topic,
            key=key,
            value=payload,
        )

    async def close(self) -> None:
        """
        Stop the Kafka producer.
        """

        if self._started:
            await self._producer.stop()
            self._started = False


def create_event_publisher() -> EventPublisher:
    """
    Create the configured event publisher.
    """

    if not settings.kafka_enabled:
        return NoopEventPublisher()

    try:
        return KafkaEventPublisher(settings.kafka_bootstrap_servers)
    except (ImportError, OSError, RuntimeError):
        return NoopEventPublisher()
