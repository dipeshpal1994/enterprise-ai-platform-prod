# Production Readiness

This checklist records the production-grade controls expected before promoting
Enterprise AI Platform beyond local development.

## Implemented Controls

- Versioned FastAPI APIs under `/api/v1`.
- Centralized Pydantic Settings configuration.
- Structured logging foundation with request correlation.
- Prometheus-compatible metrics endpoint.
- Optional OpenTelemetry exporter wiring.
- SQLAlchemy 2.0 async database layer.
- Alembic migration workflow.
- Repository and service layering.
- JWT authentication and RBAC dependencies.
- Deterministic local fallbacks for optional AI/infrastructure providers.
- Docker image with non-root runtime user and health check.
- Docker Compose services with PostgreSQL health check.
- Kubernetes base manifests and overlays.
- Terraform AWS foundation.
- CI quality gates for Ruff, MyPy, and PyTest.
- Ignored local secrets and virtual environments.

- Production startup validates unsafe `APP_ENV=production` settings before serving traffic.
- Database pool sizing, overflow, recycle, pre-ping, and statement timeout are environment-configurable.
- Production logging emits JSON by default when `APP_ENV=production` or `LOG_JSON=true`.
- Kubernetes deployment includes non-root pod/container security context, dropped capabilities, read-only root filesystem, resource requests/limits, rolling update controls, and a PodDisruptionBudget.
- Terraform ECR repositories use immutable tags, scan-on-push, encryption, lifecycle cleanup, and managed tags.
- Terraform network foundation disables default security group ingress/egress by managing the default security group as deny-by-default.
## Required Before Real Production

- Replace sample Kubernetes Secret values with a managed secret provider.
- Use strong, rotated `SECRET_KEY` values per environment.
- Configure managed PostgreSQL with backups, monitoring, and restricted network access.
- Configure managed Redis, Kafka, and Qdrant/Pinecone/Milvus if real providers are enabled.
- Add image scanning and dependency vulnerability scanning to CI.
- Add deployment approvals and environment protection rules.
- Add production dashboards and alerts for latency, errors, saturation, queue lag, token usage, and provider failures.
- Add backup restore drills and incident response ownership.
- Add data retention, audit logging, and access review procedures.

## Local Verification Gate

```bash
venv/bin/ruff format .
venv/bin/ruff check .
venv/bin/mypy app
venv/bin/pytest -v
kubectl kustomize kubernetes/overlays/dev
kubectl kustomize kubernetes/overlays/prod
```

## Deployment Gate

```bash
alembic upgrade head
docker compose build
docker compose up -d
curl http://localhost:8000/api/v1/health
curl http://localhost:8000/metrics
```

## Secret Review Gate

```bash
git status --short
git ls-files venv .venv
git grep -n -I -E 'OPENAI_API_KEY|AWS_SECRET_ACCESS_KEY|PRIVATE KEY|BEGIN RSA|ghp_|sk-' -- . ':!venv' ':!.venv'
```

Only placeholder values should appear in committed files.
