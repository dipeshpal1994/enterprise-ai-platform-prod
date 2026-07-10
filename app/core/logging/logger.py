"""
Logger utilities.

Provides a consistent mechanism for obtaining structured loggers
throughout the application.
"""

from typing import Any

import structlog


def get_logger(
    name: str | None = None,
    **context: Any,
) -> structlog.stdlib.BoundLogger:
    """
    Return a structured logger.

    Args:
        name:
            Optional logger name, typically ``__name__``.

        **context:
            Context fields automatically attached to every log entry.

    Returns:
        Configured Structlog logger.
    """

    logger = structlog.get_logger(name)

    if context:
        logger = logger.bind(**context)

    return logger
