"""
Document repository tests.
"""

from __future__ import annotations

import pytest

from app.core.enums import DocumentStatus
from app.repositories.document_repository import DocumentRepository


@pytest.mark.asyncio
async def test_create_document(
    db_session,
    test_project,
):
    repository = DocumentRepository(db_session)

    document = await repository.create(
        project_id=test_project.id,
        title="Architecture Notes",
        source="unit-test",
        content="FastAPI service repository architecture.",
        status=DocumentStatus.UPLOADED,
    )

    assert document.id is not None
    assert document.project_id == test_project.id


@pytest.mark.asyncio
async def test_create_chunk(
    db_session,
    test_document,
):
    repository = DocumentRepository(db_session)

    chunk = await repository.create_chunk(
        document_id=test_document.id,
        project_id=test_document.project_id,
        chunk_index=0,
        content="FastAPI service repository architecture.",
        embedding=[1.0, 0.0],
    )

    assert chunk.id is not None
    assert chunk.document_id == test_document.id


@pytest.mark.asyncio
async def test_list_chunks_by_project(
    db_session,
    test_document,
):
    repository = DocumentRepository(db_session)

    await repository.create_chunk(
        document_id=test_document.id,
        project_id=test_document.project_id,
        chunk_index=0,
        content="FastAPI service repository architecture.",
        embedding=[1.0, 0.0],
    )

    chunks = await repository.list_chunks_by_project(project_id=test_document.project_id)

    assert chunks
