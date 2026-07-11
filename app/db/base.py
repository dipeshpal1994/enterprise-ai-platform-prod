"""
Shared SQLAlchemy declarative base.

This module defines the application's declarative base and reusable mixins.

A naming convention is applied to SQLAlchemy metadata to ensure that
constraints and indexes receive deterministic names. This greatly improves
Alembic autogeneration and keeps migration history stable across
development environments.
"""

from __future__ import annotations

from datetime import datetime
from typing import Annotated

from sqlalchemy import DateTime, MetaData, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

# ---------------------------------------------------------------------------
# SQLAlchemy Metadata
# ---------------------------------------------------------------------------

#
# Explicit naming conventions produce deterministic constraint names,
# which is strongly recommended for Alembic-managed projects.
#
metadata = MetaData(
    naming_convention={
        "ix": "ix_%(table_name)s_%(column_0_name)s",
        "uq": "uq_%(table_name)s_%(column_0_name)s",
        "ck": "ck_%(table_name)s_%(constraint_name)s",
        "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
        "pk": "pk_%(table_name)s",
    }
)

# ---------------------------------------------------------------------------
# Common Column Types
# ---------------------------------------------------------------------------

PrimaryKey = Annotated[
    int,
    mapped_column(
        primary_key=True,
        index=True,
    ),
]


# ---------------------------------------------------------------------------
# Declarative Base
# ---------------------------------------------------------------------------


class Base(DeclarativeBase):
    """
    Root declarative base for all ORM models.
    """

    metadata = metadata


# ---------------------------------------------------------------------------
# Mixins
# ---------------------------------------------------------------------------


class TimestampMixin:
    """
    Adds audit timestamps to every entity.
    """

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )


class BaseModel(Base, TimestampMixin):
    """
    Abstract base class inherited by all ORM models.
    """

    __abstract__ = True

    id: Mapped[PrimaryKey]
