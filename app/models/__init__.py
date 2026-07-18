"""
Application ORM models.

Importing models here ensures SQLAlchemy registers them with the shared
metadata, allowing Alembic to discover them during migration generation.
"""

from app.models.ai_agent import AIAgent
from app.models.ai_project import AIProject
from app.models.background_job import BackgroundJob
from app.models.document import Document, DocumentChunk
from app.models.platform_event import PlatformEvent
from app.models.user import User

__all__ = [
    "User",
    "AIProject",
    "AIAgent",
    "Document",
    "DocumentChunk",
    "BackgroundJob",
    "PlatformEvent",
]
