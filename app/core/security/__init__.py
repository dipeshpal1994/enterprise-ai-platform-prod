"""
Security package.

This package contains reusable security utilities used throughout the
Enterprise AI Platform.

The package exposes the public security API, including password hashing,
password validation, JWT handling, and refresh token management.

Modules
-------
hashing
    Password hashing and verification.

jwt
    JWT access token management.

tokens
    Refresh token creation and validation.

password_validator
    Enterprise password policy validation.
"""

from app.core.security.hashing import PasswordHasher, password_hasher
from app.core.security.jwt import JWTManager, jwt_manager
from app.core.security.password_validator import (
    PasswordValidationError,
    PasswordValidator,
    password_validator,
)
from app.core.security.permissions import (
    require_admin,
    require_role,
    require_superuser,
    require_user,
)
from app.core.security.refresh_token import (
    RefreshTokenManager,
    refresh_token_manager,
)
from app.core.security.roles import UserRole

__all__ = [
    "PasswordHasher",
    "password_hasher",
    "PasswordValidator",
    "PasswordValidationError",
    "password_validator",
    "JWTManager",
    "jwt_manager",
    "RefreshTokenManager",
    "refresh_token_manager",
    "UserRole",
    "require_role",
    "require_user",
    "require_admin",
    "require_superuser",
]
