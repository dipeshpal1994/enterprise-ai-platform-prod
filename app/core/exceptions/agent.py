"""
Agent exceptions.
"""

from app.core.exceptions.base import AppException


class AgentNotFoundException(AppException):
    """
    Raised when an agent cannot be found.
    """

    status_code = 404
    message = "Agent not found."

    def __init__(self) -> None:
        """
        Initialize the not-found exception.
        """
        super().__init__(self.message)


class DuplicateAgentException(AppException):
    """
    Raised when a project already contains an agent with the same name.
    """

    status_code = 409

    def __init__(
        self,
        name: str,
    ) -> None:
        """
        Initialize with the conflicting agent name.
        """
        super().__init__(
            f"Agent '{name}' already exists.",
        )


class AgentAccessDeniedException(AppException):
    """
    Raised when a user cannot access the requested agent.
    """

    status_code = 403
    message = "You do not have access to this agent."

    def __init__(self) -> None:
        """
        Initialize the access-denied exception.
        """
        super().__init__(self.message)


class AgentNotExecutableException(AppException):
    """
    Raised when an agent cannot be executed in its current state.
    """

    status_code = 409

    def __init__(
        self,
        status: str,
    ) -> None:
        """
        Initialize with the current non-executable agent status.
        """
        super().__init__(
            f"Agent cannot be executed while status is '{status}'.",
        )
