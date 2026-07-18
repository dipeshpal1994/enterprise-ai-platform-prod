"""
Platform event ORM model.
"""

from __future__ import annotations

from sqlalchemy import JSON, Boolean, Enum, String, text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.enums import EventType
from app.db import BaseModel


class PlatformEvent(BaseModel):
    """
    Durable event entity for future Kafka publishing.
    """

    __tablename__ = "platform_events"

    event_type: Mapped[EventType] = mapped_column(
        Enum(EventType, name="event_type", native_enum=True),
        nullable=False,
        index=True,
    )
    topic: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    aggregate_id: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    payload: Mapped[dict[str, object]] = mapped_column(JSON, nullable=False, default=dict)
    processed: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
        server_default=text("false"),
    )
