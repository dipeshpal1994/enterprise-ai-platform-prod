"""
AI Project ORM model.

Represents an AI project owned by a user.

Projects are the primary business entity of the platform and will
later contain agents, datasets, prompts, vector indexes,
deployments and evaluation results.
"""

from __future__ import annotations

from sqlalchemy import Enum, ForeignKey, String, Text, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.enums import ProjectStatus
from app.db import BaseModel


class AIProject(BaseModel):
    """
    AI project entity.
    """

    __tablename__ = "ai_projects"

    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        index=True,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    status: Mapped[ProjectStatus] = mapped_column(
        Enum(
            ProjectStatus,
            name="project_status",
            native_enum=True,
        ),
        nullable=False,
        default=ProjectStatus.DRAFT,
        server_default=text("'DRAFT'"),
    )

    owner_id: Mapped[int] = mapped_column(
        ForeignKey(
            "users.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    owner = relationship(
        "User",
        back_populates="projects",
    )

    agents = relationship(
        "AIAgent",
        back_populates="project",
        cascade="all, delete-orphan",
    )

    documents = relationship(
        "Document",
        back_populates="project",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        """
        Return readable representation.
        """
        return (
            f"AIProject("
            f"id={self.id}, "
            f"name='{self.name}', "
            f"status='{self.status}', "
            f"owner_id={self.owner_id})"
        )
