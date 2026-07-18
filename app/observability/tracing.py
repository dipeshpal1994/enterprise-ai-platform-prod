"""
Tracing helpers.
"""

from __future__ import annotations

import importlib
from collections.abc import Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from typing import Any
from uuid import uuid4

from app.core.config import settings

request_id_context: ContextVar[str | None] = ContextVar("request_id", default=None)


def new_request_id() -> str:
    """
    Generate a request identifier.
    """

    return str(uuid4())


def get_request_id() -> str | None:
    """
    Return the current request identifier.
    """

    return request_id_context.get()


def configure_tracing() -> None:
    """
    Configure OpenTelemetry when enabled and installed.
    """

    if not settings.otel_enabled:
        return

    try:
        trace = importlib.import_module("opentelemetry.trace")
        resources = importlib.import_module("opentelemetry.sdk.resources")
        sdk_trace = importlib.import_module("opentelemetry.sdk.trace")
        export = importlib.import_module("opentelemetry.sdk.trace.export")
        otlp_export = importlib.import_module(
            "opentelemetry.exporter.otlp.proto.http.trace_exporter"
        )
    except ImportError:
        return

    provider = sdk_trace.TracerProvider(
        resource=resources.Resource.create(
            {
                "service.name": settings.app_name,
                "deployment.environment": settings.app_env,
            }
        )
    )
    exporter = otlp_export.OTLPSpanExporter(
        endpoint=f"{settings.otel_exporter_otlp_endpoint}/v1/traces",
    )
    provider.add_span_processor(export.BatchSpanProcessor(exporter))
    trace.set_tracer_provider(provider)


@contextmanager
def start_span(
    name: str,
    **attributes: object,
) -> Iterator[Any]:
    """
    Start an OpenTelemetry span when tracing is enabled.
    """

    if not settings.otel_enabled:
        yield None
        return

    try:
        trace = importlib.import_module("opentelemetry.trace")
    except ImportError:
        yield None
        return

    tracer = trace.get_tracer(__name__)
    with tracer.start_as_current_span(name) as span:
        for key, value in attributes.items():
            span.set_attribute(key, value)
        yield span
