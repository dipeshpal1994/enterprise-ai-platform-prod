"""
Health check endpoints.

These endpoints expose the health of the application.

Initially only application metadata is returned.

Future milestones will extend this endpoint with health checks for:

- PostgreSQL
- Redis
- Kafka
- Qdrant
- LLM providers
"""

from datetime import UTC, datetime

from fastapi import APIRouter

from app.core.config import settings

router = APIRouter(tags=["Health"])


@router.get(
    "/health",
    summary="Application health check",
    response_description="Current application health status",
)
async def health_check() -> dict[str, str]:
    """
    Return the current application health.

    Returns:
        Basic application health information.
    """

    return {
        "status": "healthy",
        "application": settings.app_name,
        "environment": settings.app_env,
        "version": "0.1.0",
        "timestamp": datetime.now(UTC).isoformat(),
    }
