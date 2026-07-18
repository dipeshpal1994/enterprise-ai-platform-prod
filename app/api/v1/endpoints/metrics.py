"""
Metrics endpoint.
"""

from __future__ import annotations

from fastapi import APIRouter, Response

from app.observability import metrics_registry

router = APIRouter(
    prefix="/metrics",
    tags=["Observability"],
)


@router.get("")
async def metrics() -> Response:
    """
    Return Prometheus-compatible metrics.
    """

    return Response(
        content=metrics_registry.render_prometheus(),
        media_type="text/plain; version=0.0.4",
    )
