# Testing Guide

This document is the testing source of truth for Phases 1-10.

## Test Database

Tests use PostgreSQL:

```text
postgresql+psycopg://postgres:postgres@localhost:5433/enterprise_ai_test
```

The test database must be separate from the development database.

## CI Dependency Profile

CI installs:

```bash
pip install -e ".[dev,all]"
```

The `all` extra is required because the test suite validates optional provider boundaries for Redis, Kafka, Qdrant, LLM, and observability modules even when local fallback mode is used.

## Run Tests

```bash
venv/bin/pytest -v
```

## Full Verification

```bash
venv/bin/ruff format .
venv/bin/ruff check .
venv/bin/mypy app
venv/bin/pytest -v
```

## Test Groups

```text
tests/api/            HTTP/API behavior
tests/repositories/   persistence behavior
tests/services/       business behavior
tests/unit/           utility/provider behavior
tests/migration/      migration documentation
```

## Coverage by Phase

| Phase | Test Coverage |
| --- | --- |
| Phase 1 | auth, users, projects, health, repositories, services, migrations |
| Phase 2 | jobs, events, Redis/Kafka fallback adapters |
| Phase 3 | documents, chunks, embeddings, search, vector-store fallback |
| Phase 4 | prompt chain and local LLM client |
| Phase 5 | graph runner, supervisor boundary, agent APIs |
| Phase 6 | MCP registry and API |
| Phase 10 | metrics endpoint and request middleware behavior |

## Rules

- Do not rely on test order.
- Use fixtures explicitly.
- Do not use the development database for tests.
- Keep provider tests deterministic unless CI supplies live providers.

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
