"""
Repository layer.

Repositories encapsulate all database access for the application.

Business services should use repositories instead of issuing SQLAlchemy
queries directly.
"""

from app.repositories.user_repository import UserRepository

__all__ = [
    "UserRepository",
]
