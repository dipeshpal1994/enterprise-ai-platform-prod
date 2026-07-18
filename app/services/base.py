"""
Base service.

Provides common functionality shared by all application services.
"""

from __future__ import annotations

import logging
from typing import TypeVar

RepositoryT = TypeVar("RepositoryT")

logger = logging.getLogger(__name__)


class BaseService[RepositoryT]:
    """
    Base class for all application services.
    """

    def __init__(self, repository: RepositoryT) -> None:
        """
        Store the repository used by the concrete service.
        """
        self._repository = repository

    @property
    def log(self) -> logging.Logger:
        """
        Service logger.
        """
        return logger
