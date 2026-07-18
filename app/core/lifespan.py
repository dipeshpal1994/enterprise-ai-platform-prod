"""
Application lifespan management.

This module defines the FastAPI lifespan context manager responsible for
application startup and shutdown events.

As the project evolves, this module will become the central place for
initializing and cleaning up shared infrastructure such as:

- Database connectivity
- Redis
- Kafka
- Qdrant
- Background schedulers
- Telemetry
- AI model clients
"""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.logging import get_logger
from app.observability import configure_tracing

logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """
    Manage application startup and shutdown.

    Args:
        app:
            FastAPI application instance.

    Yields:
        Control to the running application.
    """

    logger.info("Application startup initiated.")
    configure_tracing()

    logger.info("Application startup completed.")

    try:
        yield

    finally:
        logger.info("Application shutdown initiated.")

        logger.info("Application shutdown completed.")
