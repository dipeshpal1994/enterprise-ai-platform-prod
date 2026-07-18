"""
Deterministic local embedding service.
"""

from __future__ import annotations

import hashlib
import math


class LocalEmbeddingService:
    """
    Generates deterministic lightweight embeddings for local development.
    """

    def __init__(
        self,
        dimensions: int = 64,
    ) -> None:
        """
        Configure the fixed embedding vector dimension.
        """
        self._dimensions = dimensions

    def embed(
        self,
        text: str,
    ) -> list[float]:
        """
        Embed text into a normalized vector.
        """

        vector = [0.0 for _ in range(self._dimensions)]

        for token in text.lower().split():
            digest = hashlib.sha256(token.encode("utf-8")).digest()
            index = int.from_bytes(digest[:4], "big") % self._dimensions
            sign = 1.0 if digest[4] % 2 == 0 else -1.0
            vector[index] += sign

        magnitude = math.sqrt(sum(value * value for value in vector))

        if magnitude == 0:
            return vector

        return [value / magnitude for value in vector]

    def similarity(
        self,
        left: list[float],
        right: list[float],
    ) -> float:
        """
        Compute cosine similarity for normalized vectors.
        """

        return sum(
            left_value * right_value for left_value, right_value in zip(left, right, strict=False)
        )
