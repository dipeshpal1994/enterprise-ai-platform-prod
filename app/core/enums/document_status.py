"""
Document status enumeration.
"""

from __future__ import annotations

from enum import StrEnum


class DocumentStatus(StrEnum):
    """
    Supported document ingestion states.
    """

    UPLOADED = "UPLOADED"
    PROCESSING = "PROCESSING"
    INDEXED = "INDEXED"
    FAILED = "FAILED"
