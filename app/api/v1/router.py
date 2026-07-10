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

"""
API Version 1 router.

This router aggregates all endpoints belonging to API version 1.
"""

from fastapi import APIRouter

from app.api.v1.endpoints.health import router as health_router

router = APIRouter()

router.include_router(
    health_router,
)

#
# Future registrations:
#
# router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
# router.include_router(users.router, prefix="/users", tags=["Users"])
# router.include_router(health.router, tags=["Health"])
#
