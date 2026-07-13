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
    @staticmethod
    def ensure_exists(project: AIProject | None) -> AIProject:
        if project is None:
            raise ProjectNotFoundException()

        return project

    @staticmethod
    def ensure_owner(
        project: AIProject,
        owner_id: int,
    ) -> None:
        if project.owner_id != owner_id:
            raise ProjectAccessDeniedException()

    @staticmethod
    def ensure_unique(
        project: AIProject | None,
        name: str,
    ) -> None:
        if project is not None:
            raise DuplicateProjectException(name)
