# Layered Architecture

This document defines ownership boundaries for the codebase.

## Layers

```text
HTTP
  |
API Endpoint
  |
Dependency Injection
  |
Service
  |
Repository
  |
SQLAlchemy Model
  |
PostgreSQL
```

## API Layer

Path:

```text
app/api/v1/endpoints/
```

Responsibilities:

- Define HTTP routes.
- Validate request bodies and query parameters through Pydantic schemas.
- Inject security and service dependencies.
- Serialize responses.
- Convert expected domain errors to HTTP responses where necessary.

API files should not create database sessions, repositories, provider clients,
or business workflows directly.

## Service Layer

Path:

```text
app/services/
```

Responsibilities:

- Own business workflows.
- Enforce ownership and status rules.
- Coordinate repositories.
- Coordinate provider adapters.
- Emit structured logs for important actions.
- Publish durable events.

Implemented services include authentication, users, projects, agents,
documents, jobs, and events.

## Repository Layer

Path:

```text
app/repositories/
```

Responsibilities:

- Encapsulate SQLAlchemy queries.
- Persist ORM entities.
- Implement pagination and filtering.
- Commit, refresh, and rollback database changes.

Repositories do not contain business rules.

## Provider Layer

Provider adapters isolate external systems:

| Package | Responsibility |
| --- | --- |
| `app/redis/` | Cache abstraction and Redis adapter |
| `app/kafka/` | Event publisher abstraction and Kafka adapter |
| `app/vectorstores/` | Vector store abstraction and Qdrant adapter |
| `app/agents/` | LLM, prompt, chain, graph, workflow, and supervisor boundaries |
| `app/mcp/` | MCP-style local tool registry |
| `app/observability/` | Metrics, request IDs, tracing hooks |

## Dependency Injection

Path:

```text
app/services/dependencies.py
```

This file wires repositories and services for FastAPI. It is the construction
boundary for request-scoped services.

## Testing Implication

Each layer has a dedicated test style:

- API tests validate HTTP behavior.
- Service tests validate business rules.
- Repository tests validate persistence.
- Unit tests validate isolated provider and utility behavior.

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
