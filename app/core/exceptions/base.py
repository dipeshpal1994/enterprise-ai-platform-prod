"""
Base application exception.
"""

from __future__ import annotations


class AppException(Exception):
    """
    Base application exception.
    """

    status_code = 400
    message = "Application error."

    def __init__(self, message: str | None = None) -> None:
        """
        Initialize with the default class message or an override.
        """
        if message is not None:
            self.message = message

        super().__init__(self.message)
