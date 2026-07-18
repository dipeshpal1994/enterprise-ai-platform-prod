"""
Agent chain abstractions.
"""

from __future__ import annotations

from app.agents.llm import LLMClient, create_llm_client
from app.agents.prompts import PromptTemplate


class RetrievalPromptChain:
    """
    Lightweight retrieval prompt chain.
    """

    def __init__(
        self,
        prompt: PromptTemplate,
        llm: LLMClient | None = None,
    ) -> None:
        """
        Initialize the chain with a prompt and optional LLM client.
        """
        self._prompt = prompt
        self._llm = llm

    async def run(
        self,
        *,
        question: str,
        context: str,
    ) -> str:
        """
        Render a retrieval prompt.
        """

        rendered = self._prompt.format(
            question=question,
            context=context,
        )

        if self._llm is None:
            return rendered

        return await self._llm.complete(rendered)


def create_retrieval_chain(
    prompt: PromptTemplate,
) -> RetrievalPromptChain:
    """
    Create a retrieval chain with the configured LLM provider.
    """

    return RetrievalPromptChain(
        prompt,
        create_llm_client(),
    )
