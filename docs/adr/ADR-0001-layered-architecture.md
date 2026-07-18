# ADR-0001: Layered Backend Architecture

## Status

Accepted.

## Context

The platform needs to support authentication, projects, agents, RAG, background
jobs, MCP tools, optional providers, cloud deployment, and observability without
turning HTTP handlers into orchestration scripts.

## Decision

Use layered architecture:

```text
API -> Service -> Repository -> SQLAlchemy -> PostgreSQL
```

Use provider adapters for infrastructure and AI integrations:

```text
Service -> Adapter -> Redis/Kafka/Qdrant/LLM/OpenTelemetry
```

## Consequences

Positive:

- API endpoints stay thin.
- Services own business workflows.
- Repositories own persistence.
- Provider clients are isolated.
- Optional providers can have local fallbacks.
- Tests can target each layer directly.

Tradeoffs:

- More files than a tutorial-style project.
- Dependency injection must stay consistent.
- Provider boundaries need tests to avoid drift.

## Current Implementation

This decision is implemented across Phases 1-10. The project now includes
FastAPI APIs, service/repository layers, provider adapters, Docker, Kubernetes,
Terraform, MCP, RAG, agent boundaries, and observability.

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
