"""
Agent workflow primitives.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from uuid import uuid4

from app.models.ai_agent import AIAgent


@dataclass(frozen=True)
class AgentWorkflowResult:
    """
    Result returned by an agent workflow execution.
    """

    execution_id: str
    agent_id: int
    output: str
    metadata: dict[str, object] = field(default_factory=dict)


class AgentWorkflowRunner:
    """
    Lightweight workflow runner used until LangGraph is introduced.
    """

    async def run(
        self,
        *,
        agent: AIAgent,
        input_text: str,
        context: dict[str, object],
    ) -> AgentWorkflowResult:
        """
        Execute an agent workflow.
        """

        return AgentWorkflowResult(
            execution_id=str(uuid4()),
            agent_id=agent.id,
            output=(
                "Agent execution accepted. "
                "LangGraph orchestration will be connected in a later milestone."
            ),
            metadata={
                "agent_type": agent.agent_type.value,
                "input": input_text,
                "context": context,
            },
        )
