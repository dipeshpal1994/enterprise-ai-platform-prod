"""
Application exception exports.
"""

from app.core.exceptions.agent import (
    AgentAccessDeniedException,
    AgentNotExecutableException,
    AgentNotFoundException,
    DuplicateAgentException,
)
from app.core.exceptions.auth import (
    AuthenticationError,
    InvalidCredentialsError,
    InvalidRefreshTokenError,
    UserAlreadyExistsError,
    UserInactiveError,
    UserNotFoundError,
)
from app.core.exceptions.base import AppException
from app.core.exceptions.document import (
    DocumentAccessDeniedException,
    DocumentNotFoundException,
    EmptyDocumentException,
)
from app.core.exceptions.job import JobAccessDeniedException, JobNotFoundException
from app.core.exceptions.project import (
    DuplicateProjectException,
    ProjectAccessDeniedException,
    ProjectNotFoundException,
)
from app.core.exceptions.user import (
    InactiveUserException,
    UserAlreadyExistsException,
    UserNotFoundException,
)

__all__ = [
    "AppException",
    "AgentAccessDeniedException",
    "AgentNotExecutableException",
    "AgentNotFoundException",
    "AuthenticationError",
    "DocumentAccessDeniedException",
    "DocumentNotFoundException",
    "DuplicateAgentException",
    "EmptyDocumentException",
    "InvalidCredentialsError",
    "InvalidRefreshTokenError",
    "JobAccessDeniedException",
    "JobNotFoundException",
    "UserAlreadyExistsError",
    "UserInactiveError",
    "UserNotFoundError",
    "ProjectNotFoundException",
    "DuplicateProjectException",
    "ProjectAccessDeniedException",
    "UserNotFoundException",
    "UserAlreadyExistsException",
    "InactiveUserException",
]
