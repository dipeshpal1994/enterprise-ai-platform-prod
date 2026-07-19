# Enterprise AI Platform Documentation Index

This directory is the documentation source of truth for the Enterprise AI
Platform. Each document has one clear purpose and reflects the current local
implementation through Phase 10.

## Project Status

| Phase | Scope | Local Status |
| --- | --- | --- |
| Phase 1 | Backend foundation | Complete |
| Phase 2 | Redis, Kafka, workers | Complete with opt-in real adapters and local fallbacks |
| Phase 3 | Enterprise RAG | Complete locally with document ingestion, chunking, embeddings, search, and vector-store boundary |
| Phase 4 | LangChain | Complete locally with chain and LLM adapter boundaries |
| Phase 5 | LangGraph | Complete locally with graph runner, supervisor, checkpoints, and agent execution boundary |
| Phase 6 | MCP | Complete locally with tool registry, metadata, and API endpoints |
| Phase 7 | AWS | Terraform AWS foundation complete |
| Phase 8 | Terraform | Environment/module structure complete |
| Phase 9 | Kubernetes | Base manifests and overlays complete |
| Phase 10 | Observability | Request IDs, metrics, logging, and optional OTel wiring complete |

## Documentation Map

| Document | Purpose |
| --- | --- |
| `docs/PROJECT_CONTEXT.md` | Full living context for Codex, maintainers, and future sessions |
| `docs/architecture/system-overview.md` | System-level architecture across Phases 1-10 |
| `docs/architecture/layered-architecture.md` | Layer ownership and code organization |
| `docs/api/api-reference.md` | Endpoint reference |
| `docs/api/api-guide.md` | API usage guide |
| `docs/projects.md` | AI project module reference |
| `docs/agents.md` | Agent module reference |
| `docs/rag.md` | RAG and document ingestion reference |
| `docs/background-jobs.md` | Jobs, events, Redis, Kafka, and workers reference |
| `docs/mcp.md` | MCP tool registry and API reference |
| `docs/observability.md` | Logs, metrics, request IDs, tracing |
| `docs/integrations/local-providers.md` | Redis, Kafka, Qdrant, OpenAI, OTel local/provider modes |
| `docs/database/migration-guide.md` | Alembic and database migration workflow |
| `docs/development/developer-guide.md` | Developer workflow |
| `docs/development/testing-guide.md` | Test strategy and commands |
| `docs/deployment/local-development.md` | Local runtime setup |
| `docs/deployment/docker.md` | Docker and Compose usage |
| `docs/deployment/kubernetes.md` | Kubernetes manifests and overlays |
| `docs/deployment/terraform-aws.md` | Terraform AWS foundation |
| `docs/runbooks/operations-runbook.md` | Operational procedures |
| `docs/runbooks/local-troubleshooting.md` | Local failure recovery |
| `docs/production-readiness.md` | Production readiness controls and release gates |

## Standard Verification

```bash
venv/bin/ruff format .
venv/bin/ruff check .
venv/bin/mypy app
venv/bin/pytest -v
```

## Local Runtime Defaults

The default local mode requires PostgreSQL and keeps optional providers disabled:

```text
REDIS_ENABLED=false
KAFKA_ENABLED=false
QDRANT_ENABLED=false
OTEL_ENABLED=false
LLM_PROVIDER=local
```

This mode is intentionally deterministic for local development and CI.
