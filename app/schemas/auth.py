"""
Authentication schemas.

Defines request and response models used by the authentication API.
"""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.core.security.roles import UserRole


class RegisterRequest(BaseModel):
    """
    User registration request.
    """

    email: EmailStr = Field(
        ...,
        description="User email address.",
    )

    password: str = Field(
        ...,
        min_length=8,
        max_length=128,
        description="User password.",
    )

    full_name: str = Field(
        ...,
        min_length=2,
        max_length=255,
        description="Full name.",
    )


class LoginRequest(BaseModel):
    """
    Login request.
    """

    email: EmailStr = Field(
        ...,
        description="User email address.",
    )

    password: str = Field(
        ...,
        min_length=8,
        max_length=128,
        description="User password.",
    )


class RefreshTokenRequest(BaseModel):
    """
    Refresh access token request.
    """

    refresh_token: str = Field(
        ...,
        description="Refresh token.",
    )


class TokenResponse(BaseModel):
    """
    Authentication response.
    """

    access_token: str

    refresh_token: str

    token_type: str = "bearer"


class UserResponse(BaseModel):
    """
    Public user information.
    """

    model_config = ConfigDict(from_attributes=True)

    id: int

    email: EmailStr

    full_name: str

    is_active: bool

    is_superuser: bool

    role: UserRole
