# Docker Deployment

Docker supports local execution and production-style container packaging for the API and primary local dependencies.

## Phase Coverage

- Phase 1 API runtime
- Phase 2 Redis container support
- Phase 3 Qdrant container support
- Phase 9 deployment alignment with Kubernetes container runtime
- Phase 10 health and observability endpoint verification

## Files

```text
Dockerfile
docker-compose.yml
.dockerignore
```

## Dockerfile Behavior

The production-oriented image uses a builder/runtime split:

- Python 3.12 slim base image.
- Wheels are built in a builder stage.
- Runtime image installs the application from wheels.
- Optional provider dependencies are installed through `.[all]`.
- The API runs as a non-root `app` user.
- `PYTHONPATH=/app`, `APP_ENV=production`, and `DEBUG=false` are set in the runtime image.
- A container health check calls `/api/v1/health`.

## Docker Ignore Policy

`.dockerignore` excludes local-only and non-runtime files:

```text
.git
.github
venv
.venv
.env
.env.*
.pytest_cache
.mypy_cache
.ruff_cache
docs
terraform
kubernetes
tests
```

The Docker build context should not include local secrets, virtual environments, tests, or infrastructure source unless explicitly needed.

## Build Image

```bash
docker build -t enterprise-ai-platform:local .
```

## Run Local Stack

```bash
docker compose up --build
```

Services:

- `api`
- `postgres`
- `redis`
- `qdrant`

`docker-compose.yml` includes:

- PostgreSQL persistent volume.
- Qdrant persistent volume.
- PostgreSQL health check.
- API health check.
- API startup dependency on PostgreSQL health.

## Runtime Tuning

Production-relevant runtime tuning is environment-driven:

```text
DB_POOL_SIZE=10
DB_MAX_OVERFLOW=20
DB_POOL_RECYCLE_SECONDS=3600
DB_POOL_PRE_PING=true
DB_STATEMENT_TIMEOUT_MS=30000
LOG_JSON=true
```

## Required Environment

Create local environment values before running the API container:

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

To use Redis and Qdrant containers from the application:

```text
REDIS_ENABLED=true
QDRANT_ENABLED=true
```

Kafka is implemented through an adapter boundary. Add a Kafka broker service before enabling:

```text
KAFKA_ENABLED=true
```

## Health Checks

```bash
curl http://localhost:8000/api/v1/health
curl http://localhost:8000/docs
curl http://localhost:8000/api/v1/metrics
```

## Verification

```bash
docker compose config --quiet
docker compose build
docker compose up -d
docker compose ps
```

## Production Notes

Before using this image outside local development:

- Push immutable image tags, not `latest`.
- Inject secrets through a secret manager or orchestrator, not committed files.
- Run database migrations as an explicit deployment step or Kubernetes Job.
- Add image scanning and dependency vulnerability scanning.
- Configure logs, metrics, traces, dashboards, and alerts.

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
