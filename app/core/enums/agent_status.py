"""
Agent status enumeration.

Represents the operational lifecycle state of an AI agent.
"""

from __future__ import annotations

from enum import StrEnum


class AgentStatus(StrEnum):
    """
    Valid AI agent states.
    """

    DRAFT = "DRAFT"
    ACTIVE = "ACTIVE"
    DISABLED = "DISABLED"
    ARCHIVED = "ARCHIVED"
