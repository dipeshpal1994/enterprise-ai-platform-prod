# Enterprise AI Platform Documentation

This directory is the primary documentation set for the Enterprise AI Platform.
It is intended for maintainers, reviewers, and future Codex sessions.

## Reading Order

1. `docs/PROJECT_CONTEXT.md`
2. `docs/architecture/system-overview.md`
3. `docs/architecture/layered-architecture.md`
4. `docs/api/api-reference.md`
5. `docs/development/developer-guide.md`
6. `docs/development/testing-guide.md`
7. `docs/integrations/local-providers.md`
8. `docs/deployment/docker.md`
9. `docs/deployment/kubernetes.md`
10. `docs/deployment/terraform-aws.md`
11. `docs/observability.md`
12. `docs/runbooks/operations-runbook.md`

## Current Runtime Model

The project runs locally with PostgreSQL as the required durable dependency.
Redis, Kafka, Qdrant, OpenAI, and OpenTelemetry are opt-in integrations with
safe local fallbacks. This keeps local development and CI deterministic while
still exposing production-ready adapter boundaries.

## Verification

The standard verification suite is:

```bash
venv/bin/ruff format .
venv/bin/ruff check .
venv/bin/mypy app
venv/bin/pytest -v
```
