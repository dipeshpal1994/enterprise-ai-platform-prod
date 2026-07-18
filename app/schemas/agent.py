"""
Agent API schemas.
"""

from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field

from app.core.enums import AgentStatus, AgentType
from app.schemas.pagination import PaginatedResponse


class AgentListResponse(PaginatedResponse):
    """
    Paginated list of agents.
    """

    items: list[AgentResponse]


class AgentCreate(BaseModel):
    """
    Create agent request.
    """

    project_id: int
    name: str = Field(min_length=3, max_length=255)
    description: str | None = None
    agent_type: AgentType = AgentType.ASSISTANT
    system_prompt: str | None = None
    configuration: dict[str, Any] = Field(default_factory=dict)


class AgentUpdate(BaseModel):
    """
    Update agent request.
    """

    name: str | None = Field(default=None, min_length=3, max_length=255)
    description: str | None = None
    agent_type: AgentType | None = None
    status: AgentStatus | None = None
    system_prompt: str | None = None
    configuration: dict[str, Any] | None = None


class AgentExecutionRequest(BaseModel):
    """
    Execute agent request.
    """

    input: str = Field(min_length=1)
    context: dict[str, Any] = Field(default_factory=dict)


class AgentExecutionResponse(BaseModel):
    """
    Execute agent response.
    """

    execution_id: str
    agent_id: int
    output: str
    metadata: dict[str, Any]


class AgentResponse(BaseModel):
    """
    Agent response.
    """

    model_config = ConfigDict(from_attributes=True)

    id: int
    project_id: int
    name: str
    description: str | None
    agent_type: AgentType
    status: AgentStatus
    system_prompt: str | None
    configuration: dict[str, Any]
    created_at: datetime
    updated_at: datetime
