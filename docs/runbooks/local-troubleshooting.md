# Local Troubleshooting Runbook

This runbook covers common local failures for the Phase 1-10 implementation.

## PostgreSQL Connection Failure

Check Docker:

```bash
docker compose ps postgres
```

Check direct connection:

```bash
psql -h localhost -p 5433 -U postgres enterprise_ai
```

## Test Database Missing

Create:

```sql
CREATE DATABASE enterprise_ai_test;
```

## Migrations Out Of Date

```bash
venv/bin/alembic current
venv/bin/alembic history
venv/bin/alembic upgrade head
```

## Optional Provider Failure

Return to offline-safe mode:

```text
REDIS_ENABLED=false
KAFKA_ENABLED=false
QDRANT_ENABLED=false
OTEL_ENABLED=false
LLM_PROVIDER=local
```

## API Not Starting

Run:

```bash
venv/bin/ruff check .
venv/bin/mypy app
venv/bin/alembic upgrade head
venv/bin/uvicorn app.main:app --reload
```

## Tests Cannot Reach PostgreSQL

Confirm local sandbox/app permissions allow localhost access and that
PostgreSQL is listening on port `5433`.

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
