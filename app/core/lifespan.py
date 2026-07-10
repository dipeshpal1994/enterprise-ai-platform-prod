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

    #
    # Future startup initialization:
    #
    # await initialize_database()
    # await initialize_redis()
    # await initialize_kafka()
    # await initialize_qdrant()
    #

    logger.info("Application startup completed.")

    try:
        yield

    finally:
        logger.info("Application shutdown initiated.")

        #
        # Future cleanup:
        #
        # await close_database()
        # await close_redis()
        # await close_kafka()
        #

        logger.info("Application shutdown completed.")
