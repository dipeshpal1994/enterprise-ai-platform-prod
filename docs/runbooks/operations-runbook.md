# Operations Runbook

## Verify Local Health

```bash
venv/bin/ruff check .
venv/bin/mypy app
venv/bin/pytest -v
```

## Start Local Dependencies

```bash
docker compose up -d postgres redis qdrant
```

## Apply Migrations

```bash
venv/bin/alembic upgrade head
```

## Start API

```bash
venv/bin/uvicorn app.main:app --reload
```

## Check API

```text
http://localhost:8000/health
http://localhost:8000/docs
http://localhost:8000/api/v1/metrics
```

## Common Failures

### PostgreSQL Connection Refused

Confirm the configured port matches `.env`.

```bash
docker compose ps postgres
```

### Migration Drift

Check the current revision:

```bash
venv/bin/alembic current
venv/bin/alembic history
```

### Optional Provider Failure

Disable optional providers and rerun locally:

```text
REDIS_ENABLED=false
KAFKA_ENABLED=false
QDRANT_ENABLED=false
OTEL_ENABLED=false
LLM_PROVIDER=local
```
