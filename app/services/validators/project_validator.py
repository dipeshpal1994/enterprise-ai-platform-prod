"""
Project validation helpers.
"""

from __future__ import annotations

from app.core.exceptions import (
    DuplicateProjectException,
    ProjectAccessDeniedException,
    ProjectNotFoundException,
)
from app.models.ai_project import AIProject


class ProjectValidator:
    """
    Reusable project business validation helpers.
    """

    @staticmethod
    def ensure_exists(project: AIProject | None) -> AIProject:
        """
        Return a project or raise when it does not exist.
        """
        if project is None:
            raise ProjectNotFoundException()

        return project

    @staticmethod
    def ensure_owner(
        project: AIProject,
        owner_id: int,
    ) -> None:
        """
        Raise when the project does not belong to the expected owner.
        """
        if project.owner_id != owner_id:
            raise ProjectAccessDeniedException()

    @staticmethod
    def ensure_unique(
        project: AIProject | None,
        name: str,
    ) -> None:
        """
        Raise when an existing project conflicts with a requested name.
        """
        if project is not None:
            raise DuplicateProjectException(name)
