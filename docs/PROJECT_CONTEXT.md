# Enterprise AI Platform Project Context

This is the living source of truth for Codex, ChatGPT, and maintainers.

Repository root:

```text
/Users/dipeshpal/My Files/B-Drive/Career/Job/PYPROJ/enterprise-ai-platform-prod
```

Last updated:

```text
2026-07-19
```

## Project Goal

Build a production-style Enterprise AI Platform that demonstrates modern
backend engineering, enterprise AI architecture, local testability, and
cloud-native deployment foundations.

The project is designed for Senior Backend Engineer, AI Engineer, AI Platform
Engineer, and Staff Engineer portfolio review.

## Phase Status

| Phase | Scope | Current Status |
| --- | --- | --- |
| Phase 1 | Backend foundation | Complete |
| Phase 2 | Redis, Kafka, workers | Complete locally with opt-in provider adapters |
| Phase 3 | Enterprise RAG | Complete locally |
| Phase 4 | LangChain boundary | Complete locally |
| Phase 5 | LangGraph boundary | Complete locally |
| Phase 6 | MCP | Complete locally |
| Phase 7 | AWS | Terraform foundation complete |
| Phase 8 | Terraform | Module/environment foundation complete |
| Phase 9 | Kubernetes | Base/overlay manifests complete |
| Phase 10 | Observability | Local metrics, request IDs, logging, optional OTel complete |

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
  +--> Repository Layer --> SQLAlchemy Async ORM --> PostgreSQL
  |
  +--> Agent Supervisor --> Workflow Runner / Graph Runner / LLM Client
  |
  +--> RAG Pipeline --> Chunker / Embeddings / Vector Store
  |
  +--> Durable Events --> Event Publisher / Worker
  |
  +--> MCP Registry --> Tool Handlers
  |
  +--> Observability --> Logs / Metrics / Trace Hooks
```

## Key Runtime Rules

- API endpoints stay thin.
- Services own business workflows.
- Repositories own SQLAlchemy persistence.
- External providers stay behind adapters.
- Optional providers must be disabled by default.
- Local development must remain deterministic.
- Tests must not depend on provider availability except PostgreSQL.

## Implemented API Groups

- Authentication
- Users
- Projects
- Agents
- Documents
- Jobs
- MCP
- Metrics
- Health

## Implemented Models

- `User`
- `AIProject`
- `AIAgent`
- `Document`
- `DocumentChunk`
- `BackgroundJob`
- `PlatformEvent`

## Production Runtime Controls

Runtime controls added for production-grade operation:

```text
DB_POOL_SIZE=10
DB_MAX_OVERFLOW=20
DB_POOL_RECYCLE_SECONDS=3600
DB_POOL_PRE_PING=true
DB_STATEMENT_TIMEOUT_MS=30000
LOG_JSON=true
```

`APP_ENV=production` validates unsafe settings at startup, including placeholder secrets, debug mode, and invalid OpenAI provider configuration.

## Provider Modes

Default local mode:

```text
REDIS_ENABLED=false
KAFKA_ENABLED=false
QDRANT_ENABLED=false
OTEL_ENABLED=false
LLM_PROVIDER=local
```

Provider-backed mode is opt-in:

- Redis: `REDIS_ENABLED=true`
- Kafka: `KAFKA_ENABLED=true`
- Qdrant: `QDRANT_ENABLED=true`
- OpenTelemetry: `OTEL_ENABLED=true`
- OpenAI: `LLM_PROVIDER=openai`

## Important Files

```text
app/application.py
app/main.py
app/api/v1/router.py
app/services/dependencies.py
app/core/config/settings.py
app/core/security/
app/core/logging/
app/core/exception_handlers.py
app/db/
app/models/
app/repositories/
app/services/
app/agents/
app/rag/
app/vectorstores/
app/mcp/
app/redis/
app/kafka/
app/workers/
app/observability/
```

## Infrastructure Files

```text
Dockerfile
docker-compose.yml
.github/workflows/ci.yml
kubernetes/base/
kubernetes/overlays/dev/
kubernetes/overlays/prod/
terraform/shared/
terraform/modules/
terraform/environments/
```

## Documentation Files

Start with:

```text
docs/index.md
```

Then read:

```text
docs/architecture/system-overview.md
docs/architecture/layered-architecture.md
docs/api/api-reference.md
docs/integrations/local-providers.md
docs/deployment/local-development.md
docs/development/developer-guide.md
docs/development/testing-guide.md
docs/runbooks/operations-runbook.md
```

## Verification Commands

```bash
venv/bin/ruff format .
venv/bin/ruff check .
venv/bin/mypy app
venv/bin/pytest -v
```

Database:

```bash
venv/bin/alembic upgrade head
venv/bin/alembic current
```

Docker:

```bash
docker compose config --quiet
docker compose up --build
```

## Current Test Status

The latest verified suite passes:

```text
97 tests passed
```


## Production Readiness Baseline

Current production-grade repository controls:

- `venv/`, `.venv/`, `.env`, `.env.*`, caches, build outputs, and local key files are ignored.
- The Docker runtime image uses Python 3.12, installs optional provider dependencies, runs as a non-root `app` user, and exposes a health check.
- Docker Compose defines PostgreSQL, Redis, Qdrant, API health checks, persistent volumes, and startup ordering.
- CI runs Ruff, Ruff format check, MyPy, and PyTest after installing `.[dev,all]`.
- Kubernetes sample secrets are placeholders only and must be replaced through a managed secret workflow before production.
- `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`, `.github/CODEOWNERS`, and `docs/production-readiness.md` are part of the repository governance layer.

## Production Completion Notes

The project is complete for local runnable/testable demonstration. Production
deployment still requires environment-specific setup:

- AWS account and backend state
- managed PostgreSQL/Redis/Kafka/Qdrant or equivalents
- Kubernetes ingress/TLS/secrets
- live provider integration tests
- LangFuse credentials
- Grafana dashboards
- deployment pipeline and image promotion policy

## Codex Instructions

When continuing this repository:

1. Read this file and `docs/index.md`.
2. Inspect current source files before editing.
3. Make direct local edits.
4. Keep changes scoped.
5. Run formatting, linting, type checking, and tests.
6. Fix failures before finishing.
7. Update docs when behavior changes.
