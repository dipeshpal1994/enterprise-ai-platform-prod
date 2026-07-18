"""
Background job type enumeration.
"""

from __future__ import annotations

from enum import StrEnum


class JobType(StrEnum):
    """
    Supported background job types.
    """

    DOCUMENT_INGESTION = "DOCUMENT_INGESTION"
    EMBEDDING_GENERATION = "EMBEDDING_GENERATION"
    RAG_QUERY = "RAG_QUERY"
