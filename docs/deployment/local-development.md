# Local Development Deployment

## Services

The application expects PostgreSQL during local development.

Default development database:

```text
enterprise_ai
```

Default test database:

```text
enterprise_ai_test
```

## Start API

```bash
venv/bin/uvicorn app.main:app --reload
```

Swagger UI:

```text
http://localhost:8000/docs
```
