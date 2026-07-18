"""
FastAPI application factory.

This module contains the application factory responsible for creating and
configuring the FastAPI application instance.

All application initialization should happen here, including:

- metadata
- routers
- middleware
- exception handlers
- lifespan events

Keeping application creation inside a factory improves testability and
supports multiple runtime environments.
"""

from fastapi import FastAPI

from app.api.router import api_router
from app.core.config import settings
from app.core.exception_handlers import register_exception_handlers
from app.core.lifespan import lifespan
from app.core.middleware import register_middleware
from app.core.openapi import custom_openapi


def create_application() -> FastAPI:
    """
    Create and configure the FastAPI application.

    Returns:
        Configured FastAPI application instance.
    """

    app = FastAPI(
        title=settings.app_name,
        description="Enterprise AI Platform",
        version="0.1.0",
        debug=settings.debug,
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
        lifespan=lifespan,
    )

    register_middleware(app)

    register_exception_handlers(app)

    app.include_router(
        api_router,
        prefix="/api",
    )

    def openapi() -> dict[str, object]:
        """
        Return the customized OpenAPI schema.
        """
        return custom_openapi(app)

    app.openapi = openapi  # type: ignore[method-assign]

    return app
