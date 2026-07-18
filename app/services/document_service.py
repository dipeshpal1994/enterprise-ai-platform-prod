"""
Document ingestion and search service.
"""

from __future__ import annotations

from app.core.enums import DocumentStatus, EventType, JobType
from app.core.exceptions import (
    DocumentAccessDeniedException,
    DocumentNotFoundException,
    EmptyDocumentException,
)
from app.core.logging import get_logger
from app.models.document import Document, DocumentChunk
from app.rag import LocalEmbeddingService, TextChunker
from app.repositories.document_repository import DocumentRepository
from app.repositories.event_repository import EventRepository
from app.repositories.job_repository import JobRepository
from app.repositories.project_repository import ProjectRepository
from app.services.base import BaseService
from app.services.event_service import EventService
from app.services.job_service import JobService
from app.vectorstores import VectorStore, create_vector_store

logger = get_logger(__name__)


class DocumentSearchResult:
    """
    Search result returned by the document service.
    """

    def __init__(
        self,
        *,
        chunk: DocumentChunk,
        score: float,
    ) -> None:
        """
        Store the matching chunk and similarity score.
        """
        self.chunk = chunk
        self.score = score


class DocumentService(BaseService[DocumentRepository]):
    """
    Business logic for document ingestion and semantic search.
    """

    def __init__(
        self,
        repository: DocumentRepository,
        project_repository: ProjectRepository,
        job_repository: JobRepository,
        event_repository: EventRepository,
        chunker: TextChunker | None = None,
        embeddings: LocalEmbeddingService | None = None,
        vector_store: VectorStore | None = None,
    ) -> None:
        """
        Initialize document workflows and local RAG dependencies.
        """
        super().__init__(repository)
        self._project_repository = project_repository
        self._jobs = JobService(job_repository, project_repository, event_repository)
        self._events = EventService(event_repository)
        self._chunker = chunker or TextChunker()
        self._embeddings = embeddings or LocalEmbeddingService()
        self._vector_store = vector_store or create_vector_store()

    async def ingest_document(
        self,
        *,
        owner_id: int,
        project_id: int,
        title: str,
        source: str | None,
        content: str,
    ) -> tuple[Document, int]:
        """
        Ingest and index a document.
        """

        await self._ensure_project_owner(project_id=project_id, owner_id=owner_id)

        title = title.strip()
        content = content.strip()

        if not title:
            raise ValueError("Document title cannot be empty.")

        if not content:
            raise EmptyDocumentException()

        job = await self._jobs.create_job(
            job_type=JobType.DOCUMENT_INGESTION,
            project_id=project_id,
            payload={
                "title": title,
                "source": source,
            },
        )

        document = await self._repository.create(
            project_id=project_id,
            title=title,
            source=source,
            content=content,
            status=DocumentStatus.PROCESSING,
        )

        chunks = self._chunker.split(content)

        for index, chunk_text in enumerate(chunks):
            embedding = self._embeddings.embed(chunk_text)
            chunk = await self._repository.create_chunk(
                document_id=document.id,
                project_id=project_id,
                chunk_index=index,
                content=chunk_text,
                embedding=embedding,
            )
            await self._vector_store.upsert(
                id=str(chunk.id),
                vector=embedding,
                payload={
                    "chunk_id": chunk.id,
                    "document_id": document.id,
                    "project_id": project_id,
                    "chunk_index": index,
                    "content": chunk_text,
                },
            )

        document.status = DocumentStatus.INDEXED
        document = await self._repository.update(document)

        await self._jobs.mark_succeeded(
            job_id=job.id,
            result={
                "document_id": document.id,
                "chunks": len(chunks),
            },
        )

        await self._events.publish(
            event_type=EventType.DOCUMENT_INDEXED,
            topic="documents",
            aggregate_id=str(document.id),
            payload={
                "document_id": document.id,
                "project_id": project_id,
                "chunks": len(chunks),
            },
        )

        logger.info(
            "Document indexed.",
            document_id=document.id,
            project_id=project_id,
            chunks=len(chunks),
        )

        return document, job.id

    async def get_document(
        self,
        *,
        document_id: int,
        owner_id: int,
    ) -> Document:
        """
        Retrieve a document accessible to the user.
        """

        document = await self._repository.get_by_id(document_id)

        if document is None:
            raise DocumentNotFoundException()

        try:
            await self._ensure_project_owner(
                project_id=document.project_id,
                owner_id=owner_id,
            )
        except DocumentAccessDeniedException:
            raise

        return document

    async def list_documents(
        self,
        *,
        project_id: int,
        owner_id: int,
        page: int,
        page_size: int,
    ) -> tuple[list[Document], int]:
        """
        List documents for a project.
        """

        await self._ensure_project_owner(project_id=project_id, owner_id=owner_id)

        return await self._repository.list_by_project(
            project_id=project_id,
            page=page,
            page_size=page_size,
        )

    async def search(
        self,
        *,
        project_id: int,
        owner_id: int,
        query: str,
        top_k: int,
    ) -> list[DocumentSearchResult]:
        """
        Search indexed document chunks.
        """

        await self._ensure_project_owner(project_id=project_id, owner_id=owner_id)

        query_embedding = self._embeddings.embed(query)
        vector_results = await self._vector_store.search(
            vector=query_embedding,
            limit=top_k,
        )

        vector_chunk_ids: list[int] = []

        for result in vector_results:
            chunk_id = result.payload.get("chunk_id")

            if isinstance(chunk_id, int):
                vector_chunk_ids.append(chunk_id)

        if vector_chunk_ids:
            chunks_by_id = {
                chunk.id: chunk
                for chunk in await self._repository.list_chunks_by_ids(chunk_ids=vector_chunk_ids)
            }
            return [
                DocumentSearchResult(
                    chunk=chunks_by_id[chunk_id],
                    score=vector_results[index].score,
                )
                for index, chunk_id in enumerate(vector_chunk_ids)
                if chunk_id in chunks_by_id
            ]

        chunks = await self._repository.list_chunks_by_project(project_id=project_id)

        results = [
            DocumentSearchResult(
                chunk=chunk,
                score=self._embeddings.similarity(query_embedding, chunk.embedding),
            )
            for chunk in chunks
        ]

        return sorted(results, key=lambda result: result.score, reverse=True)[:top_k]

    async def _ensure_project_owner(
        self,
        *,
        project_id: int,
        owner_id: int,
    ) -> None:
        """
        Ensure the user owns the project before document access.
        """
        project = await self._project_repository.get_by_id(project_id)

        if project is None or project.owner_id != owner_id:
            raise DocumentAccessDeniedException()
