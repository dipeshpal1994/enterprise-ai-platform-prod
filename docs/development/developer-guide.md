# Developer Guide

This document is the developer workflow source of truth for the implemented
Phase 1-10 local platform.

## Setup

```bash
python3.12 -m venv venv
source venv/bin/activate
pip install -e ".[dev,all]"
cp .env.example .env
```

## Local Defaults

```text
REDIS_ENABLED=false
KAFKA_ENABLED=false
QDRANT_ENABLED=false
OTEL_ENABLED=false
LLM_PROVIDER=local
```

## Common Commands

```bash
make run
make format
make lint
make type-check
make test
```

Direct commands:

```bash
venv/bin/ruff format .
venv/bin/ruff check .
venv/bin/mypy app
venv/bin/pytest -v
venv/bin/alembic upgrade head
venv/bin/uvicorn app.main:app --reload
```

## Engineering Rules

- Keep API endpoints thin.
- Put business workflows in services.
- Put SQLAlchemy queries in repositories.
- Keep provider clients behind adapters.
- Keep optional providers disabled by default.
- Add tests for new behavior.
- Update docs when behavior changes.
- Run formatting, linting, type checking, and tests before finishing.

## Source Layout

```text
app/api          HTTP API
app/core         settings, security, logging, middleware, exceptions
app/db           engine, session, ORM base
app/models       SQLAlchemy models
app/repositories persistence layer
app/services     business logic
app/agents       AI agent and LLM boundaries
app/rag          chunking and embeddings
app/vectorstores vector store adapters
app/mcp          MCP-style tool registry
app/redis        cache adapters
app/kafka        event publisher adapters
app/workers      worker primitives
app/observability metrics and tracing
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

## Production Hygiene

Before committing:

```bash
git status --short
git ls-files venv .venv
```

Expected tracked virtual environment count is zero. Do not commit `.env`, virtual environments, generated caches, private keys, or real provider credentials.

Repository policy files:

```text
CONTRIBUTING.md
SECURITY.md
CHANGELOG.md
.github/CODEOWNERS
docs/production-readiness.md
```
