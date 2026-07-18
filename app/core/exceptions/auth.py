"""
Authentication and authorization exceptions.
"""

from app.core.exceptions.base import AppException


class AuthenticationError(AppException):
    """
    Base exception for failed authentication workflows.
    """

    status_code = 401
    message = "Authentication failed."


class InvalidCredentialsError(AuthenticationError):
    """
    Raised when submitted login credentials are invalid.
    """

    message = "Invalid email or password."


class UserAlreadyExistsError(AppException):
    """
    Raised when registration attempts to reuse an existing email.
    """

    status_code = 409
    message = "Email already registered."


class UserInactiveError(AuthenticationError):
    """
    Raised when an inactive user attempts an authenticated workflow.
    """

    message = "User account is disabled."


class InvalidRefreshTokenError(AuthenticationError):
    """
    Raised when a refresh token is missing, invalid, or expired.
    """

    message = "Invalid refresh token."


class UserNotFoundError(AppException):
    """
    Raised when a user cannot be found.
    """

    status_code = 404
    message = "User not found."
