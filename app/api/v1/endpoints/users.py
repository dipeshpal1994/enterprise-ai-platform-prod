"""
User endpoints.

Provides APIs for authenticated users.
"""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Depends

from app.core.security.permissions import require_admin
from app.models.user import User

router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.get("/protected")
async def protected(
    current_user: User = Depends(require_admin),  # noqa: B008
) -> dict[str, Any]:
    """
    Verify that the current authenticated user has administrator access.
    """
    return {
        "message": "Welcome admin.",
        "email": current_user.email,
        "role": current_user.role.value,
    }
