"""
Agent type enumeration.

Represents the supported categories of AI agents in the platform.
"""

from __future__ import annotations

from enum import StrEnum


class AgentType(StrEnum):
    """
    Supported AI agent types.
    """

    ASSISTANT = "ASSISTANT"
    RAG = "RAG"
    SQL = "SQL"
    TOOL = "TOOL"
    SUPERVISOR = "SUPERVISOR"
