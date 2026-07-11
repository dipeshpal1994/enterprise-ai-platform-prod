"""
User endpoints.

Provides APIs for authenticated users.
"""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Depends

from app.core.security import require_admin
from app.core.security.dependencies import get_current_active_user
from app.models.user import User
from app.schemas.auth import UserResponse

router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.get(
    "/me",
    response_model=UserResponse,
)
async def get_me(
    current_user: User = Depends(get_current_active_user),  # noqa: B008
) -> UserResponse:
    """
    Return the currently authenticated user.
    """
    return UserResponse.model_validate(current_user)


@router.get("/protected")
async def protected(
    current_user: User = Depends(require_admin),  # noqa: B008
) -> dict[str, Any]:
    return {
        "message": "Welcome admin.",
        "email": current_user.email,
        "role": current_user.role.value,
    }
