"""
Application configuration package.

The package exposes a singleton `settings` object that should be imported
throughout the application.

Example:
    from app.core.config import settings
"""

from app.core.config.settings import Settings, get_settings, settings

__all__ = [
    "Settings",
    "get_settings",
    "settings",
]
