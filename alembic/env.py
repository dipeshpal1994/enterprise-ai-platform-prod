"""
Alembic runtime configuration.

This module configures Alembic for the Enterprise AI Platform.

Responsibilities:
    - Load the application's database configuration.
    - Register SQLAlchemy ORM metadata.
    - Support offline migrations.
    - Support online migrations using SQLAlchemy's async engine.
    - Enable automatic migration generation.

The database URL is loaded dynamically from the application's
Pydantic Settings rather than being hardcoded in ``alembic.ini``.
"""

from __future__ import annotations

import asyncio
from logging.config import fileConfig

from alembic import context
from sqlalchemy import pool
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import AsyncEngine

from app.core.config import settings
from app.db.base import Base
from app.db.engine import create_engine

# Import all ORM models so that SQLAlchemy registers them with Base.metadata.
#
# As new models are added under app.models, importing the package here ensures
# they are included during Alembic's autogeneration process.
import app.models  # noqa: F401

# ---------------------------------------------------------------------------
# Alembic Configuration
# ---------------------------------------------------------------------------

config = context.config

# Inject the database URL from the application's configuration.
config.set_main_option("sqlalchemy.url", settings.database_url)

# Configure Python logging from alembic.ini.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# SQLAlchemy metadata used for migration autogeneration.
target_metadata = Base.metadata


# ---------------------------------------------------------------------------
# Offline Migrations
# ---------------------------------------------------------------------------

def run_migrations_offline() -> None:
    """
    Run migrations in offline mode.

    Offline mode generates SQL migration scripts without requiring a live
    database connection.
    """
    context.configure(
        url=settings.database_url,
        target_metadata=target_metadata,
        literal_binds=True,
        compare_type=True,
        compare_server_default=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


# ---------------------------------------------------------------------------
# Online Migrations
# ---------------------------------------------------------------------------

def do_run_migrations(connection: Connection) -> None:
    """
    Configure the migration context and execute pending migrations.

    Args:
        connection:
            Active SQLAlchemy connection.
    """
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        compare_type=True,
        compare_server_default=True,
    )

    with context.begin_transaction():
        context.run_migrations()


async def run_migrations_online() -> None:
    """
    Run migrations using the application's asynchronous SQLAlchemy engine.
    """
    engine: AsyncEngine = create_engine()

    async with engine.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await engine.dispose()


# ---------------------------------------------------------------------------
# Entrypoint
# ---------------------------------------------------------------------------

if context.is_offline_mode():
    run_migrations_offline()
else:
    asyncio.run(run_migrations_online())