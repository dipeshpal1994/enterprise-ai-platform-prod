"""
Database engine configuration.

This module creates the application's asynchronous SQLAlchemy engine.

The engine is initialized once and reused throughout the application's
lifecycle. Session management is intentionally implemented separately
(Task 2.5) to keep responsibilities focused.
"""

from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine

from app.core.config import settings

# Connection pool configuration.
#
# These defaults are suitable for local development and can be
# overridden in future milestones through application settings.
POOL_SIZE = 10
MAX_OVERFLOW = 20
POOL_PRE_PING = True
POOL_RECYCLE = 3600


def create_engine() -> AsyncEngine:
    """
    Create and configure the application's asynchronous SQLAlchemy engine.

    Returns:
        Configured AsyncEngine instance.
    """
    return create_async_engine(
        settings.database_url,
        echo=settings.sqlalchemy_echo,
        pool_pre_ping=POOL_PRE_PING,
        pool_size=POOL_SIZE,
        max_overflow=MAX_OVERFLOW,
        pool_recycle=POOL_RECYCLE,
        future=True,
    )


# Singleton engine used across the application.
engine: AsyncEngine = create_engine()
