"""
Application middleware registration.

This module is responsible for registering all FastAPI middleware.

Middleware should never be added directly inside the application
factory. Keeping registration centralized improves maintainability
and makes middleware ordering explicit.

Future middleware includes:

- Request logging
- Correlation IDs
- CORS
- Trusted hosts
- GZip
- Security headers
- Metrics
- OpenTelemetry
"""

from fastapi import FastAPI
from starlette.middleware.gzip import GZipMiddleware

from app.observability import ObservabilityMiddleware


def register_middleware(app: FastAPI) -> None:
    """
    Register application middleware.

    Args:
        app:
            FastAPI application instance.
    """

    app.add_middleware(GZipMiddleware)
    app.add_middleware(ObservabilityMiddleware)
