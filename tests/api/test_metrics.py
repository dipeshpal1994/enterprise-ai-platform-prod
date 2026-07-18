"""
Metrics API tests.
"""

from __future__ import annotations

import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_metrics_endpoint(
    client: AsyncClient,
):
    response = await client.get("/api/v1/metrics")

    assert response.status_code == 200
    assert "http_requests_total" in response.text
