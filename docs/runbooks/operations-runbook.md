# Operations Runbook

This is the operational checklist for the local Phase 1-10 platform.

## Verify Code Health

```bash
venv/bin/ruff format .
venv/bin/ruff check .
venv/bin/mypy app
venv/bin/pytest -v
```

## Start Local Dependencies

```bash
docker compose up -d postgres redis qdrant
```

## Apply Database Migrations

```bash
venv/bin/alembic upgrade head
```

## Start API

```bash
venv/bin/uvicorn app.main:app --reload
```

## Check Runtime

```text
http://localhost:8000/health
http://localhost:8000/docs
http://localhost:8000/api/v1/metrics
```

## Check Optional Providers

Redis:

```text
REDIS_ENABLED=true
REDIS_URL=redis://localhost:6379/0
```

Qdrant:

```text
QDRANT_ENABLED=true
QDRANT_URL=http://localhost:6333
```

Kafka:

```text
KAFKA_ENABLED=true
KAFKA_BOOTSTRAP_SERVERS=localhost:9092
```

OpenTelemetry:

```text
OTEL_ENABLED=true
OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4318
```

## Deployment Readiness

Before deploying outside local development:

- build and push image
- configure secrets
- apply migrations
- configure ingress/TLS
- configure provider endpoints
- run smoke tests
- verify metrics endpoint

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
