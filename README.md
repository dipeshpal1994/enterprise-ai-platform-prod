# Enterprise AI Platform

Production-grade FastAPI backend demonstrating enterprise backend engineering,
AI platform architecture, local provider fallbacks, cloud-native deployment
foundations, and full local testability.

## Current Status

The project is complete for local runnable/testable development across the
planned Phase 1-10 scope.

| Phase | Scope | Status |
| --- | --- | --- |
| Phase 1 | Backend foundation | Complete |
| Phase 2 | Redis, Kafka, workers | Complete locally with opt-in provider adapters |
| Phase 3 | Enterprise RAG | Complete locally |
| Phase 4 | LangChain boundary | Complete locally |
| Phase 5 | LangGraph boundary | Complete locally |
| Phase 6 | MCP | Complete locally |
| Phase 7 | AWS foundation | Complete as Terraform foundation |
| Phase 8 | Terraform | Complete as module/environment foundation |
| Phase 9 | Kubernetes | Complete as base/overlay manifests |
| Phase 10 | Observability | Complete locally with optional OTel wiring |

## Implemented Capabilities

- FastAPI application factory
- Versioned REST API under `/api/v1`
- PostgreSQL persistence
- SQLAlchemy 2.0 async ORM
- Alembic migrations
- JWT access tokens
- Refresh tokens
- bcrypt password hashing
- RBAC with `USER`, `ADMIN`, and `SUPERUSER`
- Repository pattern
- Service layer
- Project CRUD
- Agent CRUD and execution boundary
- Document ingestion
- Text chunking
- Deterministic local embeddings
- Semantic search
- Vector-store abstraction with Qdrant adapter
- Background jobs
- Durable platform events
- Redis cache abstraction with local fallback
- Kafka publisher abstraction with no-op fallback
- MCP-style tool registry and API
- Local/OpenAI-compatible LLM adapter boundary
- Graph runner and checkpoint boundary
- Structured logging
- Request IDs
- Prometheus-compatible metrics endpoint
- Optional OpenTelemetry exporter wiring
- Production-hardened Dockerfile with non-root runtime user
- Docker Compose with service health checks
- Kubernetes base manifests and dev/prod overlays
- Terraform AWS foundation
- GitHub Actions CI
- Extensive tests and documentation
- Repository governance files: `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`, `.github/CODEOWNERS`
- Production readiness checklist and release gates
- Database pool controls, production config validation, and JSON logging
- Kubernetes workload security context, resource limits, rolling updates, and disruption budget
- Terraform ECR immutability, scan-on-push, encryption, lifecycle policy, and deny-by-default VPC security group foundation

## Architecture

```text
Client
  |
FastAPI API Gateway
  |
Security Dependencies
  |
Service Layer
  |
  +--> Repository Layer --> SQLAlchemy --> PostgreSQL
  |
  +--> Agent Supervisor --> Workflow / Graph / LLM Client
  |
  +--> RAG Pipeline --> Chunker / Embeddings / Vector Store
  |
  +--> Durable Events --> Kafka Publisher / Worker
  |
  +--> MCP Registry --> Enterprise Tool Boundary
  |
  +--> Observability --> Logs / Metrics / Trace Hooks
```

## Repository Layout

```text
app/api              FastAPI routers and endpoints
app/core             settings, security, logging, middleware, exceptions
app/db               SQLAlchemy engine, sessions, base models
app/models           ORM entities
app/repositories     persistence layer
app/services         business workflows
app/agents           agent, graph, chain, LLM boundaries
app/rag              chunking and embeddings
app/vectorstores     Qdrant/vector-store adapters
app/mcp              MCP-style tool registry
app/redis            cache adapters
app/kafka            event publisher adapters
app/workers          worker primitives
app/observability    metrics, request IDs, tracing
tests                API, service, repository, unit tests
docs                 complete project documentation
terraform            AWS Terraform foundation
kubernetes           Kubernetes manifests
alembic              database migrations
```

## Local Runtime

The default local mode requires PostgreSQL and keeps optional providers disabled.

```text
REDIS_ENABLED=false
KAFKA_ENABLED=false
QDRANT_ENABLED=false
OTEL_ENABLED=false
LLM_PROVIDER=local
```

Provider-backed modes can be enabled through `.env` once the services are
available.

## Setup

```bash
python3.12 -m venv venv
source venv/bin/activate
pip install -e ".[dev,all]"
cp .env.example .env
docker compose up -d postgres redis qdrant
venv/bin/alembic upgrade head
venv/bin/uvicorn app.main:app --reload
```

Open:

```text
http://localhost:8000/docs
```

## Verification

```bash
venv/bin/ruff format .
venv/bin/ruff check .
venv/bin/mypy app
venv/bin/pytest -v
```

Current verified result:

```text
97 tests passed
```

## Documentation

Start with:

```text
docs/index.md
docs/PROJECT_CONTEXT.md
```

Important references:

- `docs/architecture/system-overview.md`
- `docs/architecture/layered-architecture.md`
- `docs/api/api-reference.md`
- `docs/integrations/local-providers.md`
- `docs/deployment/local-development.md`
- `docs/deployment/docker.md`
- `docs/deployment/kubernetes.md`
- `docs/deployment/terraform-aws.md`
- `docs/observability.md`
- `docs/runbooks/operations-runbook.md`
- `docs/production-readiness.md`

## Production Readiness

The repository now includes production-oriented hygiene controls:

- `venv/`, `.venv/`, `.env`, generated caches, key files, and build artifacts are ignored.
- Docker builds run the API as a non-root user and include a container health check.
- Docker Compose waits for PostgreSQL health before starting the API.
- CI installs `.[dev,all]` so optional provider boundaries covered by tests are available.
- Kubernetes sample secrets are explicitly documented as example-only placeholders.
- Repository governance is captured in `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`, and `.github/CODEOWNERS`.
- `docs/production-readiness.md` defines the release, deployment, and secret-review gates.

## Production Completion Notes

The project is complete for local runnable/testable portfolio demonstration.
Production rollout still requires environment-specific decisions:

- managed Redis, Kafka, and Qdrant endpoints
- AWS account, remote Terraform state, and IAM boundaries
- Kubernetes ingress, TLS, external secrets, and migration jobs
- live provider integration tests in CI
- LangFuse account and tracing configuration
- production Grafana dashboards

## License

MIT License. See `LICENSE`.
