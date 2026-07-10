"""
User ORM model.

Defines the application's user entity.

This model is the foundation for authentication, authorization,
auditing, and ownership of future AI resources.
"""

from __future__ import annotations

from sqlalchemy import Boolean
from sqlalchemy import String
from sqlalchemy import UniqueConstraint
from sqlalchemy import text
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.db import BaseModel


class User(BaseModel):
    """
    User entity.
    """

    __tablename__ = "users"

    __table_args__ = (
        UniqueConstraint(
            "email",
            name="uq_users_email",
        ),
    )

    email: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        index=True,
    )

    hashed_password: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    full_name: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text("true"),
    )

    is_superuser: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text("false"),
    )

    def __repr__(self) -> str:
        """
        Return a readable representation of the entity.
        """
        return (
            "User("
            f"id={self.id}, "
            f"email='{self.email}', "
            f"is_active={self.is_active}"
            ")"
        )
