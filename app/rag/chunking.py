"""
Document chunking service.
"""

from __future__ import annotations


class TextChunker:
    """
    Splits document text into deterministic overlapping chunks.
    """

    def __init__(
        self,
        chunk_size: int = 800,
        overlap: int = 120,
    ) -> None:
        """
        Configure deterministic chunk size and overlap.
        """
        self._chunk_size = chunk_size
        self._overlap = overlap

    def split(
        self,
        text: str,
    ) -> list[str]:
        """
        Split text into chunks.
        """

        normalized = " ".join(text.split())

        if not normalized:
            return []

        chunks: list[str] = []
        start = 0

        while start < len(normalized):
            end = min(start + self._chunk_size, len(normalized))
            chunks.append(normalized[start:end])

            if end == len(normalized):
                break

            start = max(end - self._overlap, start + 1)

        return chunks
