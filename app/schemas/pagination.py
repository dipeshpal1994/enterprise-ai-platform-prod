"""
Reusable pagination schemas.
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class PaginationParams(BaseModel):
    """
    Pagination request parameters.
    """

    page: int = Field(
        default=1,
        ge=1,
    )

    page_size: int = Field(
        default=20,
        ge=1,
        le=100,
    )

    @property
    def offset(self) -> int:
        """
        SQL OFFSET.
        """
        return (self.page - 1) * self.page_size


class PaginatedResponse(BaseModel):
    """
    Base pagination response.
    """

    total: int

    page: int

    page_size: int
