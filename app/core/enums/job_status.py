"""
Background job status enumeration.
"""

from __future__ import annotations

from enum import StrEnum


class JobStatus(StrEnum):
    """
    Supported background job states.
    """

    PENDING = "PENDING"
    RUNNING = "RUNNING"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
