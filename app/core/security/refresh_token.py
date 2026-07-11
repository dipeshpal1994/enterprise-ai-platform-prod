"""
Refresh token utilities.

Provides creation and validation of refresh tokens used for issuing
new access tokens.

The implementation intentionally mirrors the JWTManager API while
specializing behavior for refresh tokens.
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Any

from jose import JWTError, jwt

from app.core.config import settings


class RefreshTokenManager:
    """
    Refresh token manager.

    Responsible for:

    - Creating refresh tokens
    - Validating refresh tokens
    - Extracting JWT claims
    """

    TOKEN_TYPE = "refresh"

    def create_refresh_token(
        self,
        subject: str,
        expires_delta: timedelta | None = None,
        **claims: Any,
    ) -> str:
        """
        Create a signed refresh token.

        Args:
            subject:
                User identifier.

            expires_delta:
                Optional expiration override.

            **claims:
                Additional JWT claims.

        Returns:
            Encoded JWT refresh token.
        """

        now = datetime.now(UTC)

        expire = (
            now + expires_delta
            if expires_delta
            else now + timedelta(days=settings.refresh_token_expire_days)
        )

        payload: dict[str, Any] = {
            "sub": subject,
            "type": self.TOKEN_TYPE,
            "iat": now,
            "exp": expire,
        }

        payload.update(claims)

        return jwt.encode(
            payload,
            settings.secret_key,
            algorithm=settings.algorithm,
        )

    def decode_refresh_token(
        self,
        token: str,
    ) -> dict[str, Any]:
        """
        Decode and validate a refresh token.

        Args:
            token:
                JWT refresh token.

        Returns:
            Decoded payload.

        Raises:
            JWTError:
                If token is invalid or expired.
        """

        payload = jwt.decode(
            token,
            settings.secret_key,
            algorithms=[settings.algorithm],
        )

        if payload.get("type") != self.TOKEN_TYPE:
            raise JWTError("Invalid refresh token.")

        return payload

    def get_subject(
        self,
        payload: dict[str, Any],
    ) -> str | None:
        """
        Return the subject (user id) from a refresh token.
        """
        return payload.get("sub")

    def is_refresh_token(
        self,
        payload: dict[str, Any],
    ) -> bool:
        """
        Determine whether the payload represents a refresh token.
        """
        return payload.get("type") == self.TOKEN_TYPE


refresh_token_manager = RefreshTokenManager()
