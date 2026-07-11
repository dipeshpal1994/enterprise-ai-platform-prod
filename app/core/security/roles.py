"""
Application roles.

Defines the supported authorization roles for the platform.
"""

from __future__ import annotations

from enum import StrEnum


class UserRole(StrEnum):
    """
    Supported user roles.
    """

    USER = "USER"
    ADMIN = "ADMIN"
    SUPERUSER = "SUPERUSER"
