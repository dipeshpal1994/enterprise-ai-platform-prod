from app.core.exceptions.base import AppException


class AuthenticationError(AppException):
    status_code = 401
    message = "Authentication failed."


class InvalidCredentialsError(AuthenticationError):
    message = "Invalid email or password."


class UserAlreadyExistsError(AppException):
    status_code = 409
    message = "Email already registered."


class UserInactiveError(AuthenticationError):
    message = "User account is disabled."


class InvalidRefreshTokenError(AuthenticationError):
    message = "Invalid refresh token."


class UserNotFoundError(AppException):
    status_code = 404
    message = "User not found."
