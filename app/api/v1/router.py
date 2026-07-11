"""
API Version 1 router.

This router aggregates all endpoints belonging to API version 1.

Future feature routers will be registered here, including:

- Authentication
- Users
- Health
- AI
- Admin
- Monitoring
"""

from fastapi import APIRouter

from app.api.v1.endpoints.auth import router as auth_router
from app.api.v1.endpoints.health import router as health_router

router = APIRouter()

router.include_router(auth_router)

router.include_router(
    health_router,
    tags=["Health"],
)

#
# Future registrations:
#
# router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
# router.include_router(users.router, prefix="/users", tags=["Users"])
#
