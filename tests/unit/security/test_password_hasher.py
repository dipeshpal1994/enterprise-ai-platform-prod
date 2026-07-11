"""
Tests for password hashing utilities.
"""

from app.core.security.hashing import password_hasher


def test_hash_password_returns_different_value() -> None:
    """
    Hash should never equal the original password.
    """
    password = "Password@123"

    hashed = password_hasher.hash(password)

    assert hashed != password


def test_verify_valid_password() -> None:
    """
    Correct password should verify successfully.
    """
    password = "Password@123"

    hashed = password_hasher.hash(password)

    assert password_hasher.verify(password, hashed)


def test_verify_invalid_password() -> None:
    """
    Incorrect password should fail verification.
    """
    hashed = password_hasher.hash("Password@123")

    assert not password_hasher.verify(
        "WrongPassword@123",
        hashed,
    )


def test_same_password_generates_different_hashes() -> None:
    """
    Password hashing should use a random salt.
    """
    password = "Password@123"

    hash1 = password_hasher.hash(password)
    hash2 = password_hasher.hash(password)

    assert hash1 != hash2

    assert password_hasher.verify(password, hash1)
    assert password_hasher.verify(password, hash2)
