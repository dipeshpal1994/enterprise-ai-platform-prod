"""
Logger utilities.

Provides a consistent mechanism for obtaining structured loggers
throughout the application.
"""

from typing import Any, cast

import structlog


def get_logger(
    name: str | None = None,
    **context: Any,
) -> structlog.stdlib.BoundLogger:
    """
    Return a structlog logger bound with optional context fields.
    """
    logger = structlog.get_logger(name)

    if context:
        logger = logger.bind(**context)

    return cast(structlog.stdlib.BoundLogger, logger)
