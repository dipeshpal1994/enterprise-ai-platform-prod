"""
Agent tool abstractions.
"""

from __future__ import annotations

from typing import Protocol


class AgentTool(Protocol):
    """
    Protocol implemented by tools that can be called by agents.
    """

    name: str

    description: str

    async def execute(
        self,
        input_data: dict[str, object],
    ) -> dict[str, object]:
        """
        Execute the tool.
        """
