"""
Observability middleware.
"""

from __future__ import annotations

from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import Response

from app.core.logging import get_logger
from app.observability.metrics import metrics_registry, now
from app.observability.tracing import new_request_id, request_id_context

logger = get_logger(__name__)


class ObservabilityMiddleware(BaseHTTPMiddleware):
    """
    Adds request IDs, structured request logs, and in-memory metrics.
    """

    async def dispatch(
        self,
        request: Request,
        call_next: RequestResponseEndpoint,
    ) -> Response:
        """
        Process an HTTP request.
        """

        request_id = new_request_id()
        token = request_id_context.set(request_id)
        start = now()

        try:
            metrics_registry.requests.increment()
            response = await call_next(request)
            response.headers["x-request-id"] = request_id
            return response
        finally:
            status_code = getattr(locals().get("response", None), "status_code", 500)

            if int(status_code) >= 500:
                metrics_registry.errors.increment()

            logger.info(
                "HTTP request completed.",
                request_id=request_id,
                path=request.url.path,
                status_code=status_code,
                latency_ms=round((now() - start) * 1000, 2),
            )
            request_id_context.reset(token)
