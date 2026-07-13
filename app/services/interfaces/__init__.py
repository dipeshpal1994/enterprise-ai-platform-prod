"""
Service interfaces.
"""

from app.services.interfaces.auth_service import AuthServiceInterface
from app.services.interfaces.project_service import (
    ProjectServiceInterface,
)
from app.services.interfaces.user_service import (
    UserServiceInterface,
)

__all__ = [
    "AuthServiceInterface",
    "UserServiceInterface",
    "ProjectServiceInterface",
]
