"""
Authentication endpoints.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from jose import JWTError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import (
    InvalidCredentialsError,
    InvalidRefreshTokenError,
    UserAlreadyExistsError,
    UserInactiveError,
    UserNotFoundError,
)
from app.core.security.dependencies import get_current_active_user
from app.db.session import get_db_session
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.auth import (
    LoginRequest,
    RefreshTokenRequest,
    RegisterRequest,
    TokenResponse,
    UserResponse,
)
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
async def register(
    request: RegisterRequest,
    session: AsyncSession = Depends(get_db_session),  # noqa: B008
) -> UserResponse:
    """
    Register a new user.
    """

    repository = UserRepository(session)
    service = AuthService(repository)

    try:
        user = await service.register(
            email=request.email,
            password=request.password,
            full_name=request.full_name,
        )
    except UserAlreadyExistsError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc

    return UserResponse.model_validate(user)


@router.post(
    "/login",
    response_model=TokenResponse,
)
async def login(
    request: LoginRequest,
    session: AsyncSession = Depends(get_db_session),  # noqa: B008
) -> TokenResponse:
    """
    Authenticate a user.
    """

    repository = UserRepository(session)
    service = AuthService(repository)

    try:
        access_token, refresh_token = await service.authenticate(
            email=request.email,
            password=request.password,
        )
    except (
        InvalidCredentialsError,
        UserInactiveError,
    ) as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(exc),
        ) from exc

    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
    )


@router.post(
    "/token",
    response_model=TokenResponse,
    summary="OAuth2 password login",
)
async def oauth2_login(
    form_data: OAuth2PasswordRequestForm = Depends(),  # noqa: B008
    session: AsyncSession = Depends(get_db_session),  # noqa: B008
) -> TokenResponse:
    """
    OAuth2-compatible login endpoint.

    Used by Swagger UI's Authorize button.

    Username field represents the user's email address.
    """

    repository = UserRepository(session)
    service = AuthService(repository)

    try:
        access_token, refresh_token = await service.authenticate(
            email=form_data.username,
            password=form_data.password,
        )
    except (
        InvalidCredentialsError,
        UserInactiveError,
    ) as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(exc),
            headers={"WWW-Authenticate": "Bearer"},
        ) from exc

    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
    )


@router.post(
    "/refresh",
    response_model=TokenResponse,
)
async def refresh_token(
    request: RefreshTokenRequest,
    session: AsyncSession = Depends(get_db_session),  # noqa: B008
) -> TokenResponse:
    """
    Generate a new access token using a refresh token.
    """

    repository = UserRepository(session)
    service = AuthService(repository)

    try:
        access_token = await service.refresh_access_token(
            request.refresh_token,
        )

    except JWTError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token.",
        ) from exc

    except (
        InvalidRefreshTokenError,
        UserNotFoundError,
        UserInactiveError,
    ) as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(exc),
        ) from exc

    return TokenResponse(
        access_token=access_token,
        refresh_token=request.refresh_token,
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
