"""
Application lifespan management.

Startup validates production configuration and initializes observability hooks.
Shutdown is the central place for future provider cleanup.
"""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import settings
from app.core.logging import get_logger
from app.observability import configure_tracing

logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Manage application startup and shutdown."""
    logger.info("Application startup initiated.")
    settings.validate_production_ready()
    configure_tracing()
    logger.info("Application startup completed.")

    try:
        yield
    finally:
        logger.info("Application shutdown initiated.")
        logger.info("Application shutdown completed.")
