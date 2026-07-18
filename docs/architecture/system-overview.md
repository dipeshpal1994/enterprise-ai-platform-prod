# System Overview

## Runtime Architecture

```text
Client
  |
  v
FastAPI
  |
  v
Service Layer
  |
  +--> Repositories
  |      |
  |      v
  |    PostgreSQL
  |
  +--> Agent Supervisor
  |
  +--> RAG Pipeline
  |
  +--> Background Jobs and Events
```

## Implemented Phase 1 Capabilities

- Authentication and RBAC
- User profile endpoint
- AI project CRUD
- Agent CRUD and execution boundary
- Document ingestion and semantic search
- Background job tracking
- Durable platform events
- Async SQLAlchemy persistence
- Alembic migrations
- Structured logging
- Full test suite
