"""
Project exceptions.
"""

from app.core.exceptions.base import AppException


class ProjectNotFoundException(AppException):
    status_code = 404
    message = "Project not found."

    def __init__(self) -> None:
        super().__init__(
            self.message,
        )


class DuplicateProjectException(AppException):
    status_code = 409

    def __init__(
        self,
        name: str,
    ) -> None:
        super().__init__(
            f"Project '{name}' already exists.",
        )


class ProjectAccessDeniedException(AppException):
    status_code = 403
    message = "You do not have access to this project."

    def __init__(self) -> None:
        super().__init__(
            self.message,
        )
