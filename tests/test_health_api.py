"""
Health endpoint tests.
"""

from __future__ import annotations


async def test_health(client):
    """
    Health endpoint should return 200.
    """

    response = await client.get("/api/v1/health")

    assert response.status_code == 200

    body = response.json()

    assert body["status"] == "healthy"
