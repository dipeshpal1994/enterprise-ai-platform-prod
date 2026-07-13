"""
Project exceptions.
"""

from app.core.exceptions import AppException


class ProjectNotFoundException(AppException):
    def __init__(self) -> None:
        super().__init__(
            "Project not found.",
        )


class DuplicateProjectException(AppException):
    def __init__(
        self,
        name: str,
    ) -> None:
        super().__init__(
            f"Project '{name}' already exists.",
        )


class ProjectAccessDeniedException(AppException):
    def __init__(self) -> None:
        super().__init__(
            "You do not have access to this project.",
        )
