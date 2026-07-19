# Local Development Deployment

This document is the local runtime source of truth for Phases 1-10.

## Required Tooling

- Python 3.12
- PostgreSQL 16
- Docker and Docker Compose
- Make

## Required Database

Development database:

```text
enterprise_ai
```

Test database:

```text
enterprise_ai_test
```

Default local PostgreSQL port:

```text
5433
```

## Install

```bash
python3.12 -m venv venv
source venv/bin/activate
pip install -e ".[dev,all]"
```

## Environment

```bash
cp .env.example .env
```

For deterministic local mode:

```text
REDIS_ENABLED=false
KAFKA_ENABLED=false
QDRANT_ENABLED=false
OTEL_ENABLED=false
LLM_PROVIDER=local
```

## Start Dependencies

```bash
docker compose up -d postgres redis qdrant
```

Redis and Qdrant may run even when the application fallback mode is enabled.

## Apply Migrations

```bash
venv/bin/alembic upgrade head
```

## Start API

```bash
venv/bin/uvicorn app.main:app --reload
```

## Local URLs

```text
http://localhost:8000/docs
http://localhost:8000/health
http://localhost:8000/api/v1/metrics
```

## Verify

```bash
venv/bin/ruff check .
venv/bin/mypy app
venv/bin/pytest -v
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
