"""
MCP endpoints.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status

from app.core.security.permissions import require_user
from app.mcp.schemas import MCPToolCall, MCPToolDefinition, MCPToolResult
from app.mcp.server import create_registry
from app.models.user import User

router = APIRouter(
    prefix="/mcp",
    tags=["MCP"],
)


@router.get("/tools", response_model=list[MCPToolDefinition])
async def list_tools(
    current_user: User = Depends(require_user),  # noqa: B008
) -> list[MCPToolDefinition]:
    """
    List available MCP tools.
    """

    return create_registry().list_definitions()


@router.post("/tools/call", response_model=MCPToolResult)
async def call_tool(
    request: MCPToolCall,
    current_user: User = Depends(require_user),  # noqa: B008
) -> MCPToolResult:
    """
    Call an MCP tool.
    """

    registry = create_registry()

    if request.name not in registry.list_tools():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="MCP tool not found.",
        )

    return await registry.call(request)
