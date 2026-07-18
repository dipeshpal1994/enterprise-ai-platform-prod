"""
Application ORM models.

Importing models here ensures SQLAlchemy registers them with the shared
metadata, allowing Alembic to discover them during migration generation.
"""

from app.models.ai_agent import AIAgent
from app.models.ai_project import AIProject
from app.models.user import User

__all__ = [
    "User",
    "AIProject",
    "AIAgent",
]
