"""
Kafka integration package.
"""

from app.kafka.publisher import EventPublisher, NoopEventPublisher

__all__ = [
    "EventPublisher",
    "NoopEventPublisher",
]
