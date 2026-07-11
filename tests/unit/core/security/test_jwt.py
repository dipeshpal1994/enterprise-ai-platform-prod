"""
Tests for JWT utilities.
"""

from __future__ import annotations

from datetime import timedelta

import pytest
from jose import JWTError

from app.core.security.jwt import jwt_manager
from app.core.security.refresh_token import refresh_token_manager


def test_create_access_token() -> None:
    """
    Access token should be created successfully.
    """

    token = jwt_manager.create_access_token(
        subject="123",
    )

    assert isinstance(token, str)
    assert len(token) > 20


def test_decode_access_token() -> None:
    """
    Decoded access token should contain expected claims.
    """

    token = jwt_manager.create_access_token(
        subject="123",
    )

    payload = jwt_manager.decode_token(token)

    assert payload["sub"] == "123"
    assert payload["type"] == "access"


def test_verify_access_token() -> None:
    """
    verify_access_token should return payload.
    """

    token = jwt_manager.create_access_token(
        subject="42",
    )

    payload = jwt_manager.verify_access_token(token)

    assert payload["sub"] == "42"
    assert payload["type"] == "access"


def test_access_token_subject() -> None:
    """
    Subject extraction should work.
    """

    token = jwt_manager.create_access_token(
        subject="999",
    )

    payload = jwt_manager.decode_token(token)

    assert jwt_manager.get_subject(payload) == "999"


def test_is_access_token() -> None:
    """
    Access token detection.
    """

    token = jwt_manager.create_access_token(
        subject="1",
    )

    payload = jwt_manager.decode_token(token)

    assert jwt_manager.is_access_token(payload) is True


def test_verify_invalid_token() -> None:
    """
    Invalid token should raise JWTError.
    """

    with pytest.raises(JWTError):
        jwt_manager.verify_access_token(
            "not.a.valid.token",
        )


def test_expired_access_token() -> None:
    """
    Expired token should not validate.
    """

    token = jwt_manager.create_access_token(
        subject="1",
        expires_delta=timedelta(seconds=-1),
    )

    with pytest.raises(JWTError):
        jwt_manager.verify_access_token(token)


def test_create_refresh_token() -> None:
    """
    Refresh token creation.
    """

    token = refresh_token_manager.create_refresh_token(
        subject="777",
    )

    assert isinstance(token, str)


def test_decode_refresh_token() -> None:
    """
    Refresh token decoding.
    """

    token = refresh_token_manager.create_refresh_token(
        subject="777",
    )

    payload = refresh_token_manager.decode_refresh_token(
        token,
    )

    assert payload["sub"] == "777"
    assert payload["type"] == "refresh"


def test_refresh_subject() -> None:
    """
    Subject extraction from refresh token.
    """

    token = refresh_token_manager.create_refresh_token(
        subject="55",
    )

    payload = refresh_token_manager.decode_refresh_token(
        token,
    )

    assert refresh_token_manager.get_subject(payload) == "55"


def test_is_refresh_token() -> None:
    """
    Refresh token detection.
    """

    token = refresh_token_manager.create_refresh_token(
        subject="55",
    )

    payload = refresh_token_manager.decode_refresh_token(
        token,
    )

    assert refresh_token_manager.is_refresh_token(payload)


def test_access_token_not_refresh_token() -> None:
    """
    Access token must not validate as refresh token.
    """

    access = jwt_manager.create_access_token(
        subject="1",
    )

    with pytest.raises(JWTError):
        refresh_token_manager.decode_refresh_token(access)


def test_refresh_token_not_access_token() -> None:
    """
    Refresh token must not validate as access token.
    """

    refresh = refresh_token_manager.create_refresh_token(
        subject="1",
    )

    with pytest.raises(JWTError):
        jwt_manager.verify_access_token(refresh)


def test_refresh_invalid_token() -> None:
    """
    Invalid refresh token.
    """

    with pytest.raises(JWTError):
        refresh_token_manager.decode_refresh_token(
            "invalid.token",
        )


def test_token_contains_iat_and_exp() -> None:
    """
    Tokens should include iat and exp.
    """

    token = jwt_manager.create_access_token(
        subject="123",
    )

    payload = jwt_manager.decode_token(token)

    assert "iat" in payload
    assert "exp" in payload


def test_custom_claims_are_preserved() -> None:
    """
    Additional claims should survive encoding/decoding.
    """

    token = jwt_manager.create_access_token(
        subject="1",
        organization="openai",
        scope="admin",
    )

    payload = jwt_manager.decode_token(token)

    assert payload["organization"] == "openai"
    assert payload["scope"] == "admin"
