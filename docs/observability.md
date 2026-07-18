# Observability

The observability layer provides local request metrics, request IDs, structured
logs, and optional OpenTelemetry exporter wiring.

## Files

```text
app/observability/metrics.py
app/observability/middleware.py
app/observability/tracing.py
app/core/logging/
```

## Request IDs

`ObservabilityMiddleware` creates a request ID for every HTTP request and adds
it to the response as:

```text
x-request-id
```

## Metrics

Metrics are exposed at:

```text
/api/v1/metrics
```

Current metrics:

- `http_requests_total`
- `http_errors_total`

## Tracing

OpenTelemetry is disabled by default. Enable it with:

```text
OTEL_ENABLED=true
OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4318
```

## Production Follow-Ups

- Prometheus scrape configuration
- Grafana dashboards
- LangFuse AI traces
- trace sampling policy
- structured audit events
