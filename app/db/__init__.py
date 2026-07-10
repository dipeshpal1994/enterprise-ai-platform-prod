"""
Database package.

Centralized exports for the application's persistence layer.

This package contains the application's database infrastructure.

It exposes:

- SQLAlchemy engine
- Async session factory
- FastAPI session dependency

Higher layers should depend on sessions rather than interacting directly
with the engine.
"""

from app.db.base import Base, BaseModel
from app.db.engine import engine
from app.db.session import SessionLocal, get_db_session

__all__ = [
    "Base",
    "BaseModel",
    "engine",
    "SessionLocal",
    "get_db_session",
]
