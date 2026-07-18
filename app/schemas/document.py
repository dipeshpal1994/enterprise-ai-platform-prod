"""
Document API schemas.
"""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.core.enums import DocumentStatus
from app.schemas.pagination import PaginatedResponse


class DocumentCreate(BaseModel):
    """
    Create document request.
    """

    project_id: int
    title: str = Field(min_length=1, max_length=255)
    source: str | None = Field(default=None, max_length=512)
    content: str = Field(min_length=1)


class DocumentResponse(BaseModel):
    """
    Document response.
    """

    model_config = ConfigDict(from_attributes=True)

    id: int
    project_id: int
    title: str
    source: str | None
    status: DocumentStatus
    error_message: str | None
    created_at: datetime
    updated_at: datetime


class DocumentIngestionResponse(BaseModel):
    """
    Document ingestion response.
    """

    document: DocumentResponse
    job_id: int


class DocumentListResponse(PaginatedResponse):
    """
    Paginated document list.
    """

    items: list[DocumentResponse]


class DocumentSearchRequest(BaseModel):
    """
    Document search request.
    """

    project_id: int
    query: str = Field(min_length=1)
    top_k: int = Field(default=5, ge=1, le=20)


class DocumentSearchResultResponse(BaseModel):
    """
    Document search result.
    """

    document_id: int
    chunk_id: int
    chunk_index: int
    content: str
    score: float


class DocumentSearchResponse(BaseModel):
    """
    Document search response.
    """

    results: list[DocumentSearchResultResponse]
