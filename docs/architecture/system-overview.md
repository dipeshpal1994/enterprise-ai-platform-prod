# System Overview

Enterprise AI Platform is a FastAPI backend that demonstrates production-style
backend architecture and enterprise AI platform foundations.

## Phase Coverage

| Phase | Implemented Capability |
| --- | --- |
| Phase 1 | FastAPI, PostgreSQL, SQLAlchemy, Alembic, JWT auth, RBAC, repositories, services, tests |
| Phase 2 | Redis cache adapter, Kafka publisher adapter, durable events, background worker dispatcher |
| Phase 3 | Document ingestion, chunking, deterministic embeddings, semantic search, vector-store boundary |
| Phase 4 | Prompt templates, retrieval chain abstraction, local/OpenAI-compatible LLM client boundary |
| Phase 5 | Agent supervisor, workflow runner, graph runner, graph checkpoints, agent execution API |
| Phase 6 | MCP-style tool registry, tool metadata, tool invocation API |
| Phase 7 | AWS deployment foundation through Terraform modules and environments |
| Phase 8 | Terraform provider, network, ECR, and environment skeletons |
| Phase 9 | Kubernetes deployment, service, config, secret, HPA, dev/prod overlays |
| Phase 10 | Request IDs, structured logs, metrics endpoint, optional OpenTelemetry exporter |

## Runtime Architecture

```text
Client
  |
  v
FastAPI API Gateway
  |
  v
Security Dependencies
  |
  v
Service Layer
  |
  +--> Repository Layer --> SQLAlchemy AsyncSession --> PostgreSQL
  |
  +--> Agent Supervisor --> Workflow Runner / Graph Runner / LLM Client
  |
  +--> RAG Pipeline --> Chunker / Embeddings / Vector Store
  |
  +--> Durable Events --> Event Publisher / Worker
  |
  +--> MCP Registry --> Local Enterprise Tools
  |
  +--> Observability --> Logs / Metrics / Trace Hooks
```

## Local Provider Strategy

The project supports real provider adapters without requiring every provider in
local development.

| Integration | Default | Real Provider Mode |
| --- | --- | --- |
| Redis | In-memory cache | `REDIS_ENABLED=true` |
| Kafka | No-op publisher | `KAFKA_ENABLED=true` |
| Qdrant | In-memory vector store | `QDRANT_ENABLED=true` |
| LLM | Deterministic local client | `LLM_PROVIDER=openai` |
| OpenTelemetry | Disabled | `OTEL_ENABLED=true` |

## Primary Domain Resources

- `User`
- `AIProject`
- `AIAgent`
- `Document`
- `DocumentChunk`
- `BackgroundJob`
- `PlatformEvent`

## API Groups

- Authentication
- Users
- Projects
- Agents
- Documents
- Jobs
- MCP
- Metrics
- Health

## Operational Boundary

The current implementation is fully runnable and testable locally. Production
rollout requires environment-specific provider credentials, cloud state,
Kubernetes ingress/secrets, and live integration tests for managed providers.
