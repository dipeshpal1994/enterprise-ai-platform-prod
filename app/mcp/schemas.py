"""
MCP schemas.
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class MCPToolCall(BaseModel):
    """
    Tool invocation request.
    """

    name: str = Field(min_length=1)
    arguments: dict[str, object] = Field(default_factory=dict)


class MCPToolDefinition(BaseModel):
    """
    Tool metadata exposed by the local MCP server.
    """

    name: str
    description: str
    input_schema: dict[str, object] = Field(default_factory=dict)


class MCPToolResult(BaseModel):
    """
    Tool invocation result.
    """

    name: str
    result: dict[str, object]
