"""
OpenAPI schema customization.

This module provides a custom OpenAPI schema generator for the
Enterprise AI Platform.

The generated schema is cached after the first request to avoid
rebuilding it on every access.
"""

from typing import Any

from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi


def custom_openapi(app: FastAPI) -> dict[str, Any]:
    """
    Generate and cache the OpenAPI schema.

    Args:
        app:
            FastAPI application instance.

    Returns:
        OpenAPI schema.
    """

    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title="Enterprise AI Platform",
        version="0.1.0",
        summary="Enterprise-grade AI platform built with FastAPI.",
        description="""
Enterprise AI Platform provides scalable backend services for
AI-powered enterprise applications.

Features include:

- Authentication & Authorization
- User Management
- Redis Integration
- Kafka Messaging
- Retrieval-Augmented Generation (RAG)
- LangChain
- LangGraph
- Model Context Protocol (MCP)
- AWS Deployment
- Kubernetes
- Observability
""",
        routes=app.routes,
    )

    openapi_schema["info"]["contact"] = {
        "name": "Enterprise AI Platform Team",
        "email": "support@example.com",
    }

    openapi_schema["info"]["license"] = {
        "name": "MIT License",
        "url": "https://opensource.org/licenses/MIT",
    }

    openapi_schema["info"]["termsOfService"] = "https://example.com/terms"

    openapi_schema["externalDocs"] = {
        "description": "Project Documentation",
        "url": "https://github.com/your-org/enterprise-ai-platform",
    }

    app.openapi_schema = openapi_schema

    return app.openapi_schema
