"""
Authentication API tests.
"""

from __future__ import annotations

import uuid


async def test_register(client):
    """
    User registration.
    """

    email = f"{uuid.uuid4()}@example.com"

    response = await client.post(
        "/api/v1/auth/register",
        json={
            "email": email,
            "password": "Password123!",
            "full_name": "John Doe",
        },
    )

    assert response.status_code == 201

    body = response.json()

    assert body["email"] == email
    assert body["full_name"] == "John Doe"


async def test_login(client):
    """
    Login returns tokens.
    """

    email = f"{uuid.uuid4()}@example.com"

    await client.post(
        "/api/v1/auth/register",
        json={
            "email": email,
            "password": "Password123!",
            "full_name": "John Doe",
        },
    )

    response = await client.post(
        "/api/v1/auth/login",
        json={
            "email": email,
            "password": "Password123!",
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert "access_token" in body
    assert "refresh_token" in body
    assert body["token_type"] == "bearer"


async def test_login_invalid_password(client):
    """
    Login with wrong password.
    """

    email = f"{uuid.uuid4()}@example.com"

    await client.post(
        "/api/v1/auth/register",
        json={
            "email": email,
            "password": "Password123!",
            "full_name": "John Doe",
        },
    )

    response = await client.post(
        "/api/v1/auth/login",
        json={
            "email": email,
            "password": "WrongPassword1!",
        },
    )

    assert response.status_code == 401


async def test_refresh_token(client):
    """
    Refresh access token.
    """

    email = f"{uuid.uuid4()}@example.com"

    await client.post(
        "/api/v1/auth/register",
        json={
            "email": email,
            "password": "Password123!",
            "full_name": "John Doe",
        },
    )

    login = await client.post(
        "/api/v1/auth/login",
        json={
            "email": email,
            "password": "Password123!",
        },
    )

    refresh_token = login.json()["refresh_token"]

    response = await client.post(
        "/api/v1/auth/refresh",
        json={
            "refresh_token": refresh_token,
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert "access_token" in body
