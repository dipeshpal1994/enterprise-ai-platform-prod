"""
API Version 1 router.

This router aggregates all endpoints belonging to API version 1.
"""

from fastapi import APIRouter

from app.api.v1.endpoints.agents import router as agents_router
from app.api.v1.endpoints.auth import router as auth_router
from app.api.v1.endpoints.documents import router as documents_router
from app.api.v1.endpoints.health import router as health_router
from app.api.v1.endpoints.jobs import router as jobs_router
from app.api.v1.endpoints.mcp import router as mcp_router
from app.api.v1.endpoints.metrics import router as metrics_router
from app.api.v1.endpoints.projects import router as projects_router
from app.api.v1.endpoints.users import router as users_router

router = APIRouter()

router.include_router(auth_router)

router.include_router(users_router)

router.include_router(projects_router)

router.include_router(agents_router)

router.include_router(documents_router)

router.include_router(jobs_router)

router.include_router(mcp_router)

router.include_router(metrics_router)

router.include_router(
    health_router,
    tags=["Health"],
)
