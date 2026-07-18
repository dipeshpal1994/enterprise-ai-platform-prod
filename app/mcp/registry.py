"""
MCP tool registry.
"""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from dataclasses import dataclass

from app.mcp.schemas import MCPToolCall, MCPToolDefinition, MCPToolResult

MCPHandler = Callable[[dict[str, object]], Awaitable[dict[str, object]]]


@dataclass(frozen=True)
class RegisteredMCPTool:
    """
    Registered MCP tool with metadata and handler.
    """

    definition: MCPToolDefinition
    handler: MCPHandler


class MCPToolRegistry:
    """
    In-process MCP tool registry.
    """

    def __init__(self) -> None:
        """
        Initialize an empty in-process tool catalog.
        """
        self._tools: dict[str, RegisteredMCPTool] = {}

    def register(
        self,
        name: str,
        handler: MCPHandler,
        *,
        description: str,
        input_schema: dict[str, object] | None = None,
    ) -> None:
        """
        Register a tool handler.
        """

        self._tools[name] = RegisteredMCPTool(
            definition=MCPToolDefinition(
                name=name,
                description=description,
                input_schema=input_schema or {},
            ),
            handler=handler,
        )

    def list_tools(self) -> list[str]:
        """
        List registered tool names.
        """

        return sorted(self._tools)

    def list_definitions(self) -> list[MCPToolDefinition]:
        """
        List registered tool definitions.
        """

        return [self._tools[name].definition for name in self.list_tools()]

    async def call(
        self,
        call: MCPToolCall,
    ) -> MCPToolResult:
        """
        Invoke a registered tool.
        """

        tool = self._tools[call.name]

        return MCPToolResult(
            name=call.name,
            result=await tool.handler(call.arguments),
        )
