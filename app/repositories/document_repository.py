"""
Document repository.
"""

from __future__ import annotations

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.enums import DocumentStatus
from app.models.document import Document, DocumentChunk


class DocumentRepository:
    """
    Repository for documents and chunks.
    """

    def __init__(
        self,
        session: AsyncSession,
    ) -> None:
        """
        Initialize the repository with an active async session.
        """
        self.session = session

    async def get_by_id(
        self,
        document_id: int,
    ) -> Document | None:
        """
        Retrieve a document by ID.
        """

        result = await self.session.execute(select(Document).where(Document.id == document_id))

        return result.scalar_one_or_none()

    async def list_by_project(
        self,
        *,
        project_id: int,
        page: int,
        page_size: int,
    ) -> tuple[list[Document], int]:
        """
        Retrieve project documents with pagination.
        """

        stmt = (
            select(Document)
            .where(Document.project_id == project_id)
            .order_by(Document.created_at.desc())
            .offset((page - 1) * page_size)
            .limit(page_size)
        )
        count_stmt = (
            select(func.count()).select_from(Document).where(Document.project_id == project_id)
        )

        total = await self.session.scalar(count_stmt)
        result = await self.session.execute(stmt)

        return list(result.scalars().all()), total or 0

    async def create(
        self,
        *,
        project_id: int,
        title: str,
        source: str | None,
        content: str,
        status: DocumentStatus,
    ) -> Document:
        """
        Create a document.
        """

        document = Document(
            project_id=project_id,
            title=title,
            source=source,
            content=content,
            status=status,
        )

        self.session.add(document)
        await self.session.commit()
        await self.session.refresh(document)

        return document

    async def update(
        self,
        document: Document,
    ) -> Document:
        """
        Persist document changes.
        """

        await self.session.commit()
        await self.session.refresh(document)

        return document

    async def create_chunk(
        self,
        *,
        document_id: int,
        project_id: int,
        chunk_index: int,
        content: str,
        embedding: list[float],
    ) -> DocumentChunk:
        """
        Create a document chunk.
        """

        chunk = DocumentChunk(
            document_id=document_id,
            project_id=project_id,
            chunk_index=chunk_index,
            content=content,
            embedding=embedding,
        )

        self.session.add(chunk)
        await self.session.commit()
        await self.session.refresh(chunk)

        return chunk

    async def list_chunks_by_project(
        self,
        *,
        project_id: int,
    ) -> list[DocumentChunk]:
        """
        Retrieve all chunks for project-level semantic search.
        """

        result = await self.session.execute(
            select(DocumentChunk)
            .where(DocumentChunk.project_id == project_id)
            .order_by(DocumentChunk.document_id, DocumentChunk.chunk_index)
        )

        return list(result.scalars().all())

    async def list_chunks_by_ids(
        self,
        *,
        chunk_ids: list[int],
    ) -> list[DocumentChunk]:
        """
        Retrieve chunks by identifiers.
        """

        if not chunk_ids:
            return []

        result = await self.session.execute(
            select(DocumentChunk).where(DocumentChunk.id.in_(chunk_ids))
        )

        return list(result.scalars().all())

    async def rollback(self) -> None:
        """
        Roll back the current transaction.
        """

        await self.session.rollback()
