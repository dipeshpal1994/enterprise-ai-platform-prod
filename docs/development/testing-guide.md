# Testing Guide

## Test Database

Tests use PostgreSQL on:

```text
postgresql+psycopg://postgres:postgres@localhost:5433/enterprise_ai_test
```

## Run Tests

```bash
venv/bin/pytest -v
```

## Test Layers

- `tests/api/` verifies HTTP behavior.
- `tests/repositories/` verifies persistence behavior.
- `tests/services/` verifies business behavior.
- `tests/unit/` verifies isolated utility behavior.

Do not rely on test order. Request fixtures explicitly.
