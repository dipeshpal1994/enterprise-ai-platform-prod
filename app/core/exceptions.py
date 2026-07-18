"""
Application exceptions.

Defines the base exception hierarchy used throughout the application.
"""

from __future__ import annotations


class AppException(Exception):
    """
    Base application exception.
    """

    status_code = 400
    detail = "Application error."

    def __init__(self, detail: str | None = None) -> None:
        """
        Initialize with the default detail or an override.
        """
        self.detail = detail or self.detail
        super().__init__(self.detail)


class AuthenticationError(AppException):
    """
    Authentication failed.
    """

    status_code = 401
    detail = "Authentication failed."


class AuthorizationError(AppException):
    """
    Authorization failed.
    """

    status_code = 403
    detail = "Permission denied."


class ValidationError(AppException):
    """
    Business validation error.
    """

    status_code = 400
    detail = "Validation error."


class ResourceNotFoundError(AppException):
    """
    Requested resource does not exist.
    """

    status_code = 404
    detail = "Resource not found."
