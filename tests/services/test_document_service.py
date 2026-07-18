"""
Document service tests.
"""

from __future__ import annotations

import pytest

from app.core.enums import DocumentStatus
from app.core.exceptions import DocumentAccessDeniedException, EmptyDocumentException
from app.repositories.document_repository import DocumentRepository
from app.repositories.event_repository import EventRepository
from app.repositories.job_repository import JobRepository
from app.repositories.project_repository import ProjectRepository
from app.services.document_service import DocumentService


def build_service(db_session) -> DocumentService:
    return DocumentService(
        DocumentRepository(db_session),
        ProjectRepository(db_session),
        JobRepository(db_session),
        EventRepository(db_session),
    )


@pytest.mark.asyncio
async def test_ingest_document(
    db_session,
    test_user,
    test_project,
):
    service = build_service(db_session)

    document, job_id = await service.ingest_document(
        owner_id=test_user.id,
        project_id=test_project.id,
        title="Architecture Notes",
        source="service-test",
        content="FastAPI service repository architecture with RAG search.",
    )

    assert document.status == DocumentStatus.INDEXED
    assert job_id is not None


@pytest.mark.asyncio
async def test_ingest_document_rejects_empty_content(
    db_session,
    test_user,
    test_project,
):
    service = build_service(db_session)

    with pytest.raises(EmptyDocumentException):
        await service.ingest_document(
            owner_id=test_user.id,
            project_id=test_project.id,
            title="Empty",
            source=None,
            content=" ",
        )


@pytest.mark.asyncio
async def test_search_documents(
    db_session,
    test_user,
    test_project,
):
    service = build_service(db_session)

    await service.ingest_document(
        owner_id=test_user.id,
        project_id=test_project.id,
        title="RAG Notes",
        source="service-test",
        content="Retrieval augmented generation uses document chunks and embeddings.",
    )

    results = await service.search(
        owner_id=test_user.id,
        project_id=test_project.id,
        query="document embeddings",
        top_k=5,
    )

    assert results


@pytest.mark.asyncio
async def test_non_owner_cannot_list_documents(
    db_session,
    other_user,
    test_project,
):
    service = build_service(db_session)

    with pytest.raises(DocumentAccessDeniedException):
        await service.list_documents(
            owner_id=other_user.id,
            project_id=test_project.id,
            page=1,
            page_size=20,
        )
