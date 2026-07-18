"""
Project exceptions.
"""

from app.core.exceptions.base import AppException


class ProjectNotFoundException(AppException):
    """
    Raised when a project cannot be found.
    """

    status_code = 404
    message = "Project not found."

    def __init__(self) -> None:
        """
        Initialize the not-found exception.
        """
        super().__init__(
            self.message,
        )


class DuplicateProjectException(AppException):
    """
    Raised when a user creates or renames a project to a duplicate name.
    """

    status_code = 409

    def __init__(
        self,
        name: str,
    ) -> None:
        """
        Initialize with the conflicting project name.
        """
        super().__init__(
            f"Project '{name}' already exists.",
        )


class ProjectAccessDeniedException(AppException):
    """
    Raised when a user tries to access a project they do not own.
    """

    status_code = 403
    message = "You do not have access to this project."

    def __init__(self) -> None:
        """
        Initialize the access-denied exception.
        """
        super().__init__(
            self.message,
        )
