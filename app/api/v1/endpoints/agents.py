"""
Agent endpoints.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status

from app.core.security.permissions import require_user
from app.models.user import User
from app.schemas.agent import (
    AgentCreate,
    AgentExecutionRequest,
    AgentExecutionResponse,
    AgentListResponse,
    AgentResponse,
    AgentUpdate,
)
from app.services.agent_service import AgentService
from app.services.dependencies import get_agent_service

router = APIRouter(
    prefix="/agents",
    tags=["Agents"],
)


@router.post(
    "",
    response_model=AgentResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_agent(
    request: AgentCreate,
    current_user: User = Depends(require_user),  # noqa: B008
    service: AgentService = Depends(get_agent_service),  # noqa: B008
) -> AgentResponse:
    """
    Create an AI agent.
    """

    try:
        agent = await service.create_agent(
            owner_id=current_user.id,
            project_id=request.project_id,
            name=request.name,
            description=request.description,
            agent_type=request.agent_type,
            system_prompt=request.system_prompt,
            configuration=request.configuration,
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc

    return AgentResponse.model_validate(agent)


@router.get(
    "",
    response_model=AgentListResponse,
)
async def list_agents(
    project_id: int = Query(
        description="Project identifier.",
    ),
    page: int = Query(
        default=1,
        ge=1,
    ),
    page_size: int = Query(
        default=20,
        ge=1,
        le=100,
    ),
    current_user: User = Depends(require_user),  # noqa: B008
    service: AgentService = Depends(get_agent_service),  # noqa: B008
) -> AgentListResponse:
    """
    List AI agents for a project.
    """

    agents, total = await service.list_agents(
        owner_id=current_user.id,
        project_id=project_id,
        page=page,
        page_size=page_size,
    )

    return AgentListResponse(
        items=[AgentResponse.model_validate(agent) for agent in agents],
        total=total,
        page=page,
        page_size=page_size,
    )


@router.get(
    "/{agent_id}",
    response_model=AgentResponse,
)
async def get_agent(
    agent_id: int,
    current_user: User = Depends(require_user),  # noqa: B008
    service: AgentService = Depends(get_agent_service),  # noqa: B008
) -> AgentResponse:
    """
    Retrieve an AI agent.
    """

    agent = await service.get_agent(
        owner_id=current_user.id,
        agent_id=agent_id,
    )

    return AgentResponse.model_validate(agent)


@router.put(
    "/{agent_id}",
    response_model=AgentResponse,
)
async def update_agent(
    agent_id: int,
    request: AgentUpdate,
    current_user: User = Depends(require_user),  # noqa: B008
    service: AgentService = Depends(get_agent_service),  # noqa: B008
) -> AgentResponse:
    """
    Update an AI agent.
    """

    try:
        agent = await service.update_agent(
            owner_id=current_user.id,
            agent_id=agent_id,
            name=request.name,
            description=request.description,
            agent_type=request.agent_type,
            status=request.status,
            system_prompt=request.system_prompt,
            configuration=request.configuration,
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc

    return AgentResponse.model_validate(agent)


@router.delete(
    "/{agent_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_agent(
    agent_id: int,
    current_user: User = Depends(require_user),  # noqa: B008
    service: AgentService = Depends(get_agent_service),  # noqa: B008
) -> Response:
    """
    Delete an AI agent.
    """

    await service.delete_agent(
        owner_id=current_user.id,
        agent_id=agent_id,
    )

    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post(
    "/{agent_id}/execute",
    response_model=AgentExecutionResponse,
)
async def execute_agent(
    agent_id: int,
    request: AgentExecutionRequest,
    current_user: User = Depends(require_user),  # noqa: B008
    service: AgentService = Depends(get_agent_service),  # noqa: B008
) -> AgentExecutionResponse:
    """
    Execute an AI agent.
    """

    result = await service.execute_agent(
        owner_id=current_user.id,
        agent_id=agent_id,
        input_text=request.input,
        context=request.context,
    )

    return AgentExecutionResponse(
        execution_id=result.execution_id,
        agent_id=result.agent_id,
        output=result.output,
        metadata=result.metadata,
    )
