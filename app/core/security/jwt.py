"""
JWT utilities.

Provides creation and validation of JSON Web Tokens (JWT)
used for authentication.

This module intentionally exposes a small API so the rest of
the application never interacts with python-jose directly.
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Any

from jose import JWTError, jwt

from app.core.config import settings


class JWTManager:
    """
    JSON Web Token manager.

    Responsible for:

    - Creating access tokens
    - Decoding JWTs
    - Validating signatures
    - Validating expiration
    """

    def create_access_token(
        self,
        subject: str,
        expires_delta: timedelta | None = None,
        **claims: Any,
    ) -> str:
        """
        Create a signed JWT access token.

        Args:
            subject:
                User identifier.

            expires_delta:
                Optional custom expiration.

            **claims:
                Additional JWT claims.

        Returns:
            Encoded JWT.
        """

        now = datetime.now(UTC)

        expire = (
            now + expires_delta
            if expires_delta
            else now + timedelta(minutes=settings.access_token_expire_minutes)
        )

        payload: dict[str, Any] = {
            "sub": subject,
            "type": "access",
            "iat": now,
            "exp": expire,
        }

        payload.update(claims)

        return jwt.encode(
            payload,
            settings.secret_key,
            algorithm=settings.algorithm,
        )

    def decode_token(
        self,
        token: str,
    ) -> dict[str, Any]:
        """
        Decode and validate a JWT.

        Args:
            token:
                JWT string.

        Returns:
            JWT payload.

        Raises:
            JWTError:
                If the token is invalid or expired.
        """

        return jwt.decode(
            token,
            settings.secret_key,
            algorithms=[settings.algorithm],
        )

    def is_access_token(
        self,
        payload: dict[str, Any],
    ) -> bool:
        """
        Determine whether the payload represents an access token.
        """
        return payload.get("type") == "access"

    def get_subject(
        self,
        payload: dict[str, Any],
    ) -> str | None:
        """
        Return the JWT subject.
        """
        return payload.get("sub")

    def verify_access_token(
        self,
        token: str,
    ) -> dict[str, Any]:
        """
        Verify an access token.

        Returns:
            JWT payload.

        Raises:
            JWTError:
                If token is invalid.
        """

        payload = self.decode_token(token)

        if not self.is_access_token(payload):
            raise JWTError("Invalid token type.")

        return payload


jwt_manager = JWTManager()
