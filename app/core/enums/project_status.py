"""
Project status enumeration.

Represents the lifecycle state of an AI project.
"""

from __future__ import annotations

from enum import StrEnum


class ProjectStatus(StrEnum):
    """
    Valid AI project states.
    """

    DRAFT = "DRAFT"

    ACTIVE = "ACTIVE"

    ARCHIVED = "ARCHIVED"
