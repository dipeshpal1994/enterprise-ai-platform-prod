# Local Troubleshooting Runbook

## PostgreSQL Connection Failure

Check that PostgreSQL is running and listening on port `5433`.

```bash
psql -h localhost -p 5433 -U postgres enterprise_ai
```

## Test Database Missing

Create the test database:

```sql
CREATE DATABASE enterprise_ai_test;
```

## Migrations Out of Date

Run:

```bash
venv/bin/alembic upgrade head
```
