"""
FastAPI security dependencies.

Provides reusable authentication and authorization dependencies
used by protected API endpoints.
"""

from __future__ import annotations

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security.jwt import jwt_manager
from app.db.session import get_db_session
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.services.user_service import UserService

#
# OAuth2 Bearer authentication.
#
oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/api/v1/auth/token",
)


async def get_current_user(
    token: str = Depends(oauth2_scheme),
    session: AsyncSession = Depends(get_db_session),  # noqa: B008
) -> User:
    """
    Return the authenticated user.

    Raises:
        HTTPException(401):
            If the token is invalid or the user cannot be found.
    """

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials.",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt_manager.verify_access_token(token)

        subject = jwt_manager.get_subject(payload)

        if subject is None:
            raise credentials_exception

    except JWTError as exc:
        raise credentials_exception from exc

    repository = UserRepository(session)
    service = UserService(repository)

    user = await service.get_user(int(subject))

    if user is None:
        raise credentials_exception

    return user


async def get_current_active_user(
    current_user: User = Depends(get_current_user),  # noqa: B008
) -> User:
    """
    Return the authenticated active user.
    """

    if not current_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Inactive user.",
        )

    return current_user


async def get_current_superuser(
    current_user: User = Depends(get_current_active_user),  # noqa: B008
) -> User:
    """
    Return the authenticated superuser.
    """

    if not current_user.is_superuser:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions.",
        )

    return current_user
