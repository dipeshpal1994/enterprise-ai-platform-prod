# ADR-0001: Layered Backend Architecture

## Status

Accepted

## Context

The platform needs to support authentication, project management, AI agents,
RAG, background jobs, and future enterprise integrations without turning API
handlers into large orchestration scripts.

## Decision

Use a layered architecture:

```text
API -> Service -> Repository -> SQLAlchemy -> PostgreSQL
```

## Consequences

- API endpoints stay thin.
- Services own business workflows.
- Repositories own persistence.
- SQLAlchemy is isolated from the API layer.
- Tests can target each layer directly.
