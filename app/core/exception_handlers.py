"""
Centralized exception handlers.

This module registers global exception handlers for the application.
"""

from http import HTTPStatus

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.exceptions import AppException
from app.core.logging import get_logger

logger = get_logger(__name__)


def register_exception_handlers(app: FastAPI) -> None:
    """
    Register global exception handlers.

    Args:
        app:
            FastAPI application.
    """

    @app.exception_handler(AppException)
    async def app_exception_handler(
        request: Request,
        exc: AppException,
    ) -> JSONResponse:
        """
        Convert domain exceptions into consistent JSON responses.
        """
        logger.warning(
            "Application exception",
            path=str(request.url.path),
            message=exc.message,
        )

        return JSONResponse(
            status_code=exc.status_code,
            content={
                "detail": exc.message,
            },
        )

    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(
        request: Request,
        exc: StarletteHTTPException,
    ) -> JSONResponse:
        """
        Normalize FastAPI and Starlette HTTP exceptions.
        """
        logger.warning(
            "HTTP exception",
            path=str(request.url.path),
            status_code=exc.status_code,
        )

        return JSONResponse(
            status_code=exc.status_code,
            content={
                "detail": exc.detail,
            },
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request,
        exc: RequestValidationError,
    ) -> JSONResponse:
        """
        Return request validation errors in the standard API envelope.
        """
        logger.warning(
            "Validation error",
            path=str(request.url.path),
        )

        return JSONResponse(
            status_code=HTTPStatus.UNPROCESSABLE_ENTITY,
            content={
                "detail": exc.errors(),
            },
        )

    @app.exception_handler(Exception)
    async def unhandled_exception_handler(
        request: Request,
        exc: Exception,
    ) -> JSONResponse:
        """
        Hide unexpected exception details from API clients.
        """
        logger.exception(
            "Unhandled exception",
            path=str(request.url.path),
        )

        return JSONResponse(
            status_code=HTTPStatus.INTERNAL_SERVER_ERROR,
            content={
                "detail": "Internal Server Error",
            },
        )
