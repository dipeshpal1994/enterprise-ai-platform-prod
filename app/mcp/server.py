"""
Default MCP server registry.
"""

from __future__ import annotations

from datetime import UTC, datetime

from app.mcp.registry import MCPToolRegistry


async def health_tool(
    arguments: dict[str, object],
) -> dict[str, object]:
    """
    Return MCP health information.
    """

    return {
        "status": "ok",
        "arguments": arguments,
    }


async def time_tool(
    arguments: dict[str, object],
) -> dict[str, object]:
    """
    Return the current server time.
    """

    _ = arguments
    return {
        "timestamp": datetime.now(UTC).isoformat(),
    }


def create_registry() -> MCPToolRegistry:
    """
    Create the default MCP registry.
    """

    registry = MCPToolRegistry()
    registry.register(
        "health",
        health_tool,
        description="Return MCP server health information.",
        input_schema={
            "type": "object",
            "additionalProperties": True,
        },
    )
    registry.register(
        "time",
        time_tool,
        description="Return the current server timestamp.",
        input_schema={
            "type": "object",
            "additionalProperties": False,
        },
    )

    return registry
