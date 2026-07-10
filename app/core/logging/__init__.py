"""
Logging package.

This package centralizes logging configuration for the Enterprise AI Platform.

The application should obtain loggers using the exported
`get_logger` function rather than configuring logging directly.
"""

from app.core.logging.logger import get_logger
from app.core.logging.config import configure_logging

__all__ = [
    "configure_logging",
    "get_logger",
]