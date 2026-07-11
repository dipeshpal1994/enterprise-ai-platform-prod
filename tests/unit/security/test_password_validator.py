"""
Tests for password validation.
"""

import pytest

from app.core.security.password_validator import (
    PasswordValidationError,
    password_validator,
)


def test_valid_password() -> None:
    """
    A valid enterprise password should pass validation.
    """
    password_validator.validate("Password@123")


@pytest.mark.parametrize(
    "password",
    [
        "",
        "abc",
        "123456",
        "password",
        "PASSWORD",
        "Pass123",
        "pass@123",
        "PASSWORD@123",
    ],
)
def test_invalid_passwords(password: str) -> None:
    """
    Invalid passwords should raise PasswordValidationError.
    """
    with pytest.raises(PasswordValidationError):
        password_validator.validate(password)


def test_password_without_uppercase() -> None:
    with pytest.raises(PasswordValidationError):
        password_validator.validate("password@123")


def test_password_without_lowercase() -> None:
    with pytest.raises(PasswordValidationError):
        password_validator.validate("PASSWORD@123")


def test_password_without_digit() -> None:
    with pytest.raises(PasswordValidationError):
        password_validator.validate("Password@")


def test_password_without_special_character() -> None:
    with pytest.raises(PasswordValidationError):
        password_validator.validate("Password123")


def test_password_too_short() -> None:
    with pytest.raises(PasswordValidationError):
        password_validator.validate("Ab1@")


def test_password_with_all_requirements() -> None:
    password_validator.validate("Enterprise@123")
