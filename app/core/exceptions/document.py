"""
Document exceptions.
"""

from app.core.exceptions.base import AppException


class DocumentNotFoundException(AppException):
    """
    Raised when a document cannot be found.
    """

    status_code = 404
    message = "Document not found."

    def __init__(self) -> None:
        super().__init__(self.message)


class DocumentAccessDeniedException(AppException):
    """
    Raised when a user cannot access a document.
    """

    status_code = 403
    message = "You do not have access to this document."

    def __init__(self) -> None:
        super().__init__(self.message)


class EmptyDocumentException(AppException):
    """
    Raised when a document has no indexable content.
    """

    status_code = 400
    message = "Document content cannot be empty."

    def __init__(self) -> None:
        super().__init__(self.message)
