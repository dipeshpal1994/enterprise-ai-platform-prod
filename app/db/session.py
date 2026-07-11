"""
Database session management.

This module provides the application's asynchronous SQLAlchemy session
factory and FastAPI dependency.

Sessions are created from the shared engine and automatically cleaned up
after use. Business logic should depend on an AsyncSession rather than
creating database connections directly.
"""

from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
)

from app.db.engine import engine

# Session factory used throughout the application.
#
# expire_on_commit=False prevents SQLAlchemy from automatically expiring
# ORM objects after a successful commit, which avoids unnecessary reloads.
SessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
)


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Yield a database session.

    This dependency is intended for FastAPI endpoints and services.
    A session is automatically closed after the request completes,
    regardless of whether it succeeds or fails.

    Yields:
        An active AsyncSession.
    """
    async with SessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()
