"""
Prompt template utilities.
"""

from __future__ import annotations


class PromptTemplate:
    """
    Minimal prompt template used before LangChain is connected.
    """

    def __init__(
        self,
        template: str,
    ) -> None:
        """
        Store the prompt template string.
        """
        self._template = template

    def format(
        self,
        **values: object,
    ) -> str:
        """
        Render the prompt template.
        """

        return self._template.format(**values)
