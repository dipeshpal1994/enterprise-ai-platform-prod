"""
Password validation utilities.

This module contains the application's password policy.

Password validation is intentionally kept separate from password hashing
so that password rules can evolve independently of the hashing algorithm.
"""

from __future__ import annotations

import re


class PasswordValidationError(ValueError):
    """
    Raised when a password does not satisfy the application's password policy.
    """


class PasswordValidator:
    """
    Enterprise password validator.

    Rules:

    - Minimum length: 8
    - Maximum length: 128
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one digit
    - At least one special character
    """

    MIN_LENGTH = 8
    MAX_LENGTH = 128

    _UPPERCASE = re.compile(r"[A-Z]")
    _LOWERCASE = re.compile(r"[a-z]")
    _DIGIT = re.compile(r"\d")
    _SPECIAL = re.compile(r"[!@#$%^&*()_\-+=\[\]{}|\\:;\"'<>,.?/~`]")

    def validate(self, password: str) -> None:
        """
        Validate a password.

        Raises:
            PasswordValidationError
                If the password violates any policy rule.
        """

        if len(password) < self.MIN_LENGTH:
            raise PasswordValidationError(
                f"Password must contain at least {self.MIN_LENGTH} characters."
            )

        if len(password) > self.MAX_LENGTH:
            raise PasswordValidationError(f"Password cannot exceed {self.MAX_LENGTH} characters.")

        if not self._UPPERCASE.search(password):
            raise PasswordValidationError("Password must contain at least one uppercase letter.")

        if not self._LOWERCASE.search(password):
            raise PasswordValidationError("Password must contain at least one lowercase letter.")

        if not self._DIGIT.search(password):
            raise PasswordValidationError("Password must contain at least one numeric digit.")

        if not self._SPECIAL.search(password):
            raise PasswordValidationError("Password must contain at least one special character.")

    def is_valid(self, password: str) -> bool:
        """
        Return whether the password satisfies the password policy.
        """

        try:
            self.validate(password)
            return True
        except PasswordValidationError:
            return False


password_validator = PasswordValidator()
