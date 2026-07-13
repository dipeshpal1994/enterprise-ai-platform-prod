"""
User ORM model.

Defines the application's user entity.

This model is the foundation for authentication, authorization,
auditing, and ownership of future AI resources.
"""

from __future__ import annotations

from sqlalchemy import Boolean, Enum, String, UniqueConstraint, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.security.roles import UserRole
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

    projects = relationship(
        "AIProject",
        back_populates="owner",
        cascade="all, delete-orphan",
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

    role: Mapped[UserRole] = mapped_column(
        Enum(
            UserRole,
            name="user_role",
            native_enum=True,
        ),
        nullable=False,
        default=UserRole.USER,
        server_default=UserRole.USER.value,
    )

    def __repr__(self) -> str:
        """
        Return a readable representation of the entity.
        """
        return f"User(id={self.id}, email='{self.email}', is_active={self.is_active})"
