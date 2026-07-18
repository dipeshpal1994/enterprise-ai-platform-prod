"""
Agent supervisor.
"""

from __future__ import annotations

from app.agents.workflows import AgentWorkflowResult, AgentWorkflowRunner
from app.models.ai_agent import AIAgent


class AgentSupervisor:
    """
    Coordinates agent workflow execution.
    """

    def __init__(
        self,
        runner: AgentWorkflowRunner | None = None,
    ) -> None:
        """
        Initialize the supervisor with the configured workflow runner.
        """
        self._runner = runner or AgentWorkflowRunner()

    async def execute(
        self,
        *,
        agent: AIAgent,
        input_text: str,
        context: dict[str, object],
    ) -> AgentWorkflowResult:
        """
        Execute an agent through the configured workflow runner.
        """

        return await self._runner.run(
            agent=agent,
            input_text=input_text,
            context=context,
        )
