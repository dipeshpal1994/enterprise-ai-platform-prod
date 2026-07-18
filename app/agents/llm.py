"""
LLM provider adapters.
"""

from __future__ import annotations

import importlib
from typing import Any, Protocol

from app.core.config import settings


class LLMClient(Protocol):
    """
    Async LLM client contract.
    """

    async def complete(
        self,
        prompt: str,
    ) -> str:
        """
        Generate a text completion.
        """


class LocalLLMClient:
    """
    Deterministic local LLM used for tests and offline development.
    """

    async def complete(
        self,
        prompt: str,
    ) -> str:
        """
        Return a deterministic local response.
        """

        return f"local-response: {prompt[:500]}"


class OpenAIChatClient:
    """
    OpenAI-backed chat adapter loaded only when configured.
    """

    def __init__(
        self,
        *,
        api_key: str,
        model: str,
    ) -> None:
        """
        Initialize the OpenAI client using runtime configuration.
        """
        openai = importlib.import_module("openai")
        self._client: Any = openai.AsyncOpenAI(api_key=api_key)
        self._model = model

    async def complete(
        self,
        prompt: str,
    ) -> str:
        """
        Generate a chat completion.
        """

        response = await self._client.chat.completions.create(
            model=self._model,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        content = response.choices[0].message.content
        return str(content or "")


def create_llm_client() -> LLMClient:
    """
    Create the configured LLM client.
    """

    if settings.llm_provider.lower() != "openai" or not settings.openai_api_key:
        return LocalLLMClient()

    try:
        return OpenAIChatClient(
            api_key=settings.openai_api_key,
            model=settings.llm_model,
        )
    except (ImportError, OSError, RuntimeError):
        return LocalLLMClient()
