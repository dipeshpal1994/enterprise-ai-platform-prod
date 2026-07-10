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


def register_middleware(app: FastAPI) -> None:
    """
    Register application middleware.

    Args:
        app:
            FastAPI application instance.
    """

    #
    # Future middleware registration examples:
    #
    # app.add_middleware(
    #     CORSMiddleware,
    #     allow_origins=[...],
    #     allow_credentials=True,
    #     allow_methods=["*"],
    #     allow_headers=["*"],
    # )
    #
    # app.add_middleware(GZipMiddleware)
    #
    # app.add_middleware(RequestLoggingMiddleware)
    #
    # app.add_middleware(CorrelationIdMiddleware)
    #
    pass
