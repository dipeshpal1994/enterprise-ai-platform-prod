"""
Root API router.

This module exposes the application's top-level API router and aggregates
all versioned API routers.

Future API versions (v2, v3, etc.) can be added here without changing the
application factory.
"""

from fastapi import APIRouter

from app.api.v1.router import router as v1_router

api_router = APIRouter()

api_router.include_router(
    v1_router,
    prefix="/v1",
    tags=["API v1"],
)
