"""
Authorization dependencies.

Provides reusable FastAPI dependencies for role-based access control.
"""

from collections.abc import Awaitable, Callable

from fastapi import Depends, HTTPException, status

from app.core.security.dependencies import get_current_active_user
from app.core.security.roles import UserRole
from app.models.user import User


def require_role(
    *roles: UserRole,
) -> Callable[..., Awaitable[User]]:
    """
    Require the authenticated user to have one of the specified roles.
    """

    async def dependency(
        current_user: User = Depends(get_current_active_user),  # noqa: B008
    ) -> User:
        """
        Validate the current user's role at request time.
        """
        if current_user.role not in roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions.",
            )

        return current_user

    return dependency


require_user = require_role(UserRole.USER)

require_admin = require_role(
    UserRole.ADMIN,
    UserRole.SUPERUSER,
)

require_superuser = require_role(
    UserRole.SUPERUSER,
)
