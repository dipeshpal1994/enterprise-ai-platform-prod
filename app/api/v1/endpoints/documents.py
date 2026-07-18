"""
Document endpoints.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.core.security.permissions import require_user
from app.models.user import User
from app.schemas.document import (
    DocumentCreate,
    DocumentIngestionResponse,
    DocumentListResponse,
    DocumentResponse,
    DocumentSearchRequest,
    DocumentSearchResponse,
    DocumentSearchResultResponse,
)
from app.services.dependencies import get_document_service
from app.services.document_service import DocumentService

router = APIRouter(
    prefix="/documents",
    tags=["Documents"],
)


@router.post(
    "",
    response_model=DocumentIngestionResponse,
    status_code=status.HTTP_201_CREATED,
)
async def ingest_document(
    request: DocumentCreate,
    current_user: User = Depends(require_user),  # noqa: B008
    service: DocumentService = Depends(get_document_service),  # noqa: B008
) -> DocumentIngestionResponse:
    """
    Ingest and index a document.
    """

    try:
        document, job_id = await service.ingest_document(
            owner_id=current_user.id,
            project_id=request.project_id,
            title=request.title,
            source=request.source,
            content=request.content,
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc

    return DocumentIngestionResponse(
        document=DocumentResponse.model_validate(document),
        job_id=job_id,
    )


@router.get(
    "",
    response_model=DocumentListResponse,
)
async def list_documents(
    project_id: int = Query(description="Project identifier."),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    current_user: User = Depends(require_user),  # noqa: B008
    service: DocumentService = Depends(get_document_service),  # noqa: B008
) -> DocumentListResponse:
    """
    List project documents.
    """

    documents, total = await service.list_documents(
        owner_id=current_user.id,
        project_id=project_id,
        page=page,
        page_size=page_size,
    )

    return DocumentListResponse(
        items=[DocumentResponse.model_validate(document) for document in documents],
        total=total,
        page=page,
        page_size=page_size,
    )


@router.post(
    "/search",
    response_model=DocumentSearchResponse,
)
async def search_documents(
    request: DocumentSearchRequest,
    current_user: User = Depends(require_user),  # noqa: B008
    service: DocumentService = Depends(get_document_service),  # noqa: B008
) -> DocumentSearchResponse:
    """
    Search indexed document chunks.
    """

    results = await service.search(
        owner_id=current_user.id,
        project_id=request.project_id,
        query=request.query,
        top_k=request.top_k,
    )

    return DocumentSearchResponse(
        results=[
            DocumentSearchResultResponse(
                document_id=result.chunk.document_id,
                chunk_id=result.chunk.id,
                chunk_index=result.chunk.chunk_index,
                content=result.chunk.content,
                score=result.score,
            )
            for result in results
        ],
    )


@router.get(
    "/{document_id}",
    response_model=DocumentResponse,
)
async def get_document(
    document_id: int,
    current_user: User = Depends(require_user),  # noqa: B008
    service: DocumentService = Depends(get_document_service),  # noqa: B008
) -> DocumentResponse:
    """
    Retrieve a document.
    """

    document = await service.get_document(
        owner_id=current_user.id,
        document_id=document_id,
    )

    return DocumentResponse.model_validate(document)
