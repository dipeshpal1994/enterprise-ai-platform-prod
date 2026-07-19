"""
Database engine configuration.

The async SQLAlchemy engine is created once and reused for the application
lifetime. Pool settings come from typed configuration so local, CI, and
production environments can be tuned independently.
"""

from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine

from app.core.config import settings


def create_engine() -> AsyncEngine:
    """Create and configure the asynchronous SQLAlchemy engine."""
    return create_async_engine(
        settings.database_url,
        echo=settings.sqlalchemy_echo,
        pool_pre_ping=settings.db_pool_pre_ping,
        pool_size=settings.db_pool_size,
        max_overflow=settings.db_max_overflow,
        pool_recycle=settings.db_pool_recycle_seconds,
        connect_args={
            "options": f"-c statement_timeout={settings.db_statement_timeout_ms}",
        },
    )


engine: AsyncEngine = create_engine()
