"""
Application ORM models.

Importing models here ensures SQLAlchemy registers them with the shared
metadata, allowing Alembic to discover them during migration generation.
"""

from app.models.user import User

__all__ = [
    "User",
]
