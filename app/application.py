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

from app.core.config import settings
from app.core.lifespan import lifespan
from app.api.router import api_router
from app.core.openapi import custom_openapi
from app.core.middleware import register_middleware
from app.core.exception_handlers import register_exception_handlers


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

    #
    # Future tasks will register:
    #
    # - lifespan
    # - middleware
    # - exception handlers
    # - routers
    #

    app.include_router(
        api_router,
        prefix="/api",
    )

    app.include_router(
        api_router,
        prefix="/api",
    )

    app.openapi = lambda: custom_openapi(app)

    return app
