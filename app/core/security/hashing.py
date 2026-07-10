"""
Password hashing utilities.

This module provides password hashing and verification functionality
used throughout the Enterprise AI Platform.

Password hashing is intentionally encapsulated behind a dedicated class
so that the hashing implementation can be changed without affecting the
rest of the application.

Currently supported:

- bcrypt
- Password hashing
- Password verification
"""

from __future__ import annotations

import bcrypt


class PasswordHasher:
    """
    Password hashing service.

    Provides helper methods for hashing and verifying passwords.

    This class should be used throughout the application instead of
    calling the bcrypt library directly.
    """

    def hash(self, password: str) -> str:
        """
        Hash a plain-text password.

        Args:
            password:
                Plain-text password.

        Returns:
            bcrypt password hash.
        """
        hashed = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt(),
        )
        return hashed.decode("utf-8")

    def verify(
        self,
        plain_password: str,
        hashed_password: str,
    ) -> bool:
        """
        Verify a password against a stored hash.

        Args:
            plain_password:
                User supplied password.

            hashed_password:
                Password hash stored in the database.

        Returns:
            True if the password is valid.
        """
        return bcrypt.checkpw(
            plain_password.encode("utf-8"),
            hashed_password.encode("utf-8"),
        )

    def needs_rehash(self, hashed_password: str) -> bool:
        """
        Determine whether a stored hash should be upgraded.

        This is a placeholder implementation. Since we're using bcrypt
        directly (without Passlib's CryptContext), automatic hash upgrade
        detection isn't available. This method provides a stable API that
        can be enhanced in the future if we introduce configurable work
        factor validation or migrate to another algorithm.

        Args:
            hashed_password:
                Existing password hash.

        Returns:
            False.
        """
        _ = hashed_password
        return False


# Singleton used throughout the application.
password_hasher = PasswordHasher()
