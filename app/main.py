"""
Application entrypoint.

This module exposes the ASGI application consumed by Uvicorn.

The FastAPI instance itself is created by the application factory.
"""

from app.application import create_application

app = create_application()
