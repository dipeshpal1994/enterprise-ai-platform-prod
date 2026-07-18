# Architecture Summary

This is the short architecture summary. The complete architecture documents are:

- `docs/architecture/system-overview.md`
- `docs/architecture/layered-architecture.md`
- `docs/PROJECT_CONTEXT.md`

## Core Pattern

```text
FastAPI Endpoint
  |
Service
  |
Repository
  |
SQLAlchemy
  |
PostgreSQL
```

## AI Extension Pattern

```text
Service
  |
  +--> Agent Supervisor / Graph
  +--> RAG Pipeline / Vector Store
  +--> MCP Tool Registry
  +--> Durable Events / Publisher
```

## Infrastructure Pattern

```text
Docker Compose for local development
Kubernetes manifests for orchestration
Terraform modules/environments for AWS foundation
OpenTelemetry hooks and Prometheus-compatible metrics
```

## Current State

The project is complete for local runnable/testable development through Phase
10. Production deployment requires environment-specific provider credentials,
cloud state, ingress, secrets, and live provider integration tests.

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
