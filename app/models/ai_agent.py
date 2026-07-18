"""
AI Agent ORM model.

Represents a configurable AI agent scoped to an AI project.
"""

from __future__ import annotations

from typing import Any

from sqlalchemy import JSON, Enum, ForeignKey, String, Text, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.enums import AgentStatus, AgentType
from app.db import BaseModel


class AIAgent(BaseModel):
    """
    AI agent entity.
    """

    __tablename__ = "ai_agents"

    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        index=True,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    agent_type: Mapped[AgentType] = mapped_column(
        Enum(
            AgentType,
            name="agent_type",
            native_enum=True,
        ),
        nullable=False,
        default=AgentType.ASSISTANT,
        server_default=AgentType.ASSISTANT.value,
    )

    status: Mapped[AgentStatus] = mapped_column(
        Enum(
            AgentStatus,
            name="agent_status",
            native_enum=True,
        ),
        nullable=False,
        default=AgentStatus.DRAFT,
        server_default=AgentStatus.DRAFT.value,
    )

    system_prompt: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    configuration: Mapped[dict[str, Any]] = mapped_column(
        JSON,
        nullable=False,
        default=dict,
        server_default=text("'{}'::json"),
    )

    project_id: Mapped[int] = mapped_column(
        ForeignKey(
            "ai_projects.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    project = relationship(
        "AIProject",
        back_populates="agents",
    )

    def __repr__(self) -> str:
        """
        Return readable representation.
        """
        return (
            f"AIAgent("
            f"id={self.id}, "
            f"name='{self.name}', "
            f"agent_type='{self.agent_type}', "
            f"status='{self.status}', "
            f"project_id={self.project_id})"
        )
