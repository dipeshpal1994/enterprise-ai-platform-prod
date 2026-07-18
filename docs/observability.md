# Observability

The observability subsystem provides request IDs, structured logs,
Prometheus-compatible metrics, and optional OpenTelemetry exporter wiring.

## Phase Coverage

- Phase 1 introduced structured logging.
- Phase 10 added request observability middleware, metrics, request IDs, and
  optional OpenTelemetry setup.

## Files

```text
app/core/logging/config.py
app/core/logging/logger.py
app/observability/metrics.py
app/observability/middleware.py
app/observability/tracing.py
app/api/v1/endpoints/metrics.py
```

## Request IDs

Every request receives an `x-request-id` response header. The request ID is also
available through the tracing context variable.

## Metrics

Endpoint:

```text
GET /api/v1/metrics
```

Current metrics:

- `http_requests_total`
- `http_errors_total`

## Tracing

Default:

```text
OTEL_ENABLED=false
```

Provider mode:

```text
OTEL_ENABLED=true
OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4318
```

When enabled and optional OpenTelemetry packages are installed, spans export to
the configured OTLP HTTP endpoint.

## Logging

Application logging uses `structlog`. Services log major business events such
as user registration, project creation, agent execution, and document indexing.

## Tests

```text
tests/api/test_metrics.py
```

## Phase 1-10 Context

- Phase 1: backend foundation, authentication, database, repositories, services, REST APIs, tests, and docs.
- Phase 2: Redis/Kafka abstractions, durable events, and worker foundations.
- Phase 3: document ingestion, RAG chunking, embeddings, semantic search, and vector-store boundary.
- Phase 4: LangChain-compatible prompt, chain, and LLM provider boundaries.
- Phase 5: LangGraph-compatible graph, supervisor, checkpoint, and agent execution boundaries.
- Phase 6: MCP-style tool registry, metadata, and invocation API.
- Phase 7: AWS deployment foundation.
- Phase 8: Terraform module and environment foundation.
- Phase 9: Kubernetes manifests and overlays.
- Phase 10: structured logging, request IDs, metrics, and optional OpenTelemetry.
