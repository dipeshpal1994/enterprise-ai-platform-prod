"""
Vector store adapters.
"""

from __future__ import annotations

import importlib
from dataclasses import dataclass
from typing import Any, Protocol

from app.core.config import settings


@dataclass(frozen=True)
class VectorSearchResult:
    """
    Vector search result.
    """

    id: str
    score: float
    payload: dict[str, object]


class VectorStore(Protocol):
    """
    Async vector store contract.
    """

    async def upsert(
        self,
        *,
        id: str,
        vector: list[float],
        payload: dict[str, object],
    ) -> None:
        """
        Insert or update a vector.
        """

    async def search(
        self,
        *,
        vector: list[float],
        limit: int,
    ) -> list[VectorSearchResult]:
        """
        Search similar vectors.
        """


class InMemoryVectorStore:
    """
    Local vector store used until Qdrant is connected.
    """

    def __init__(self) -> None:
        """
        Initialize an empty process-local vector index.
        """
        self._vectors: dict[str, tuple[list[float], dict[str, object]]] = {}

    async def upsert(
        self,
        *,
        id: str,
        vector: list[float],
        payload: dict[str, object],
    ) -> None:
        """
        Insert or update a vector.
        """

        self._vectors[id] = (vector, payload)

    async def search(
        self,
        *,
        vector: list[float],
        limit: int,
    ) -> list[VectorSearchResult]:
        """
        Search vectors by cosine similarity.
        """

        results = [
            VectorSearchResult(
                id=item_id,
                score=sum(left * right for left, right in zip(vector, stored_vector, strict=False)),
                payload=payload,
            )
            for item_id, (stored_vector, payload) in self._vectors.items()
        ]

        return sorted(results, key=lambda result: result.score, reverse=True)[:limit]


class QdrantVectorStore:
    """
    Qdrant-backed vector store adapter.
    """

    def __init__(
        self,
        *,
        url: str,
        collection: str,
        dimensions: int,
    ) -> None:
        """
        Initialize the Qdrant async client and collection metadata.
        """
        qdrant_client = importlib.import_module("qdrant_client")
        qdrant_models = importlib.import_module("qdrant_client.models")
        self._client: Any = qdrant_client.AsyncQdrantClient(url=url)
        self._models: Any = qdrant_models
        self._collection = collection
        self._dimensions = dimensions

    async def ensure_collection(self) -> None:
        """
        Create the collection when it does not exist.
        """

        collections = await self._client.get_collections()
        names = {collection.name for collection in collections.collections}

        if self._collection in names:
            return

        await self._client.create_collection(
            collection_name=self._collection,
            vectors_config=self._models.VectorParams(
                size=self._dimensions,
                distance=self._models.Distance.COSINE,
            ),
        )

    async def upsert(
        self,
        *,
        id: str,
        vector: list[float],
        payload: dict[str, object],
    ) -> None:
        """
        Insert or update a vector in Qdrant.
        """

        await self.ensure_collection()
        await self._client.upsert(
            collection_name=self._collection,
            points=[
                self._models.PointStruct(
                    id=id,
                    vector=vector,
                    payload=payload,
                )
            ],
        )

    async def search(
        self,
        *,
        vector: list[float],
        limit: int,
    ) -> list[VectorSearchResult]:
        """
        Search vectors in Qdrant.
        """

        await self.ensure_collection()
        results = await self._client.search(
            collection_name=self._collection,
            query_vector=vector,
            limit=limit,
        )

        return [
            VectorSearchResult(
                id=str(result.id),
                score=float(result.score),
                payload=dict(result.payload or {}),
            )
            for result in results
        ]


def create_vector_store() -> VectorStore:
    """
    Create the best available vector store for the current environment.
    """

    if not settings.qdrant_enabled:
        return InMemoryVectorStore()

    try:
        return QdrantVectorStore(
            url=settings.qdrant_url,
            collection=settings.qdrant_collection,
            dimensions=settings.vector_dimensions,
        )
    except (ImportError, OSError, RuntimeError):
        return InMemoryVectorStore()
