"""
Platform event type enumeration.
"""

from __future__ import annotations

from enum import StrEnum


class EventType(StrEnum):
    """
    Supported platform event types.
    """

    DOCUMENT_INDEXED = "DOCUMENT_INDEXED"
    JOB_CREATED = "JOB_CREATED"
    JOB_SUCCEEDED = "JOB_SUCCEEDED"
    JOB_FAILED = "JOB_FAILED"
