# Layered Architecture

The application follows a layered backend architecture:

```text
HTTP Client
    |
FastAPI Endpoint
    |
Security Dependency
    |
Service
    |
Repository
    |
SQLAlchemy AsyncSession
    |
PostgreSQL
```

## API Layer

Files under `app/api/v1/endpoints/` handle HTTP concerns only:

- route declaration
- request parsing
- response serialization
- dependency injection
- translating domain exceptions into HTTP responses where needed

Endpoints should not instantiate SQLAlchemy sessions, repositories, or low-level
provider clients directly.

## Service Layer

Files under `app/services/` contain business use cases:

- authentication
- project ownership rules
- agent lifecycle rules
- document ingestion and search orchestration
- background job creation
- durable event creation

Services may coordinate multiple repositories. They should not import FastAPI or
build HTTP responses.

## Repository Layer

Files under `app/repositories/` isolate persistence:

- SQLAlchemy queries
- pagination
- inserts and updates
- transaction commit, rollback, and refresh operations

Repositories should not contain business rules.

## Provider Layer

Provider adapters live in focused packages:

- `app/redis/`
- `app/kafka/`
- `app/vectorstores/`
- `app/agents/`
- `app/mcp/`
- `app/observability/`

Each adapter has a local fallback so the project remains runnable without every
external dependency.

## Dependency Injection

`app/services/dependencies.py` wires repositories and services for FastAPI.
This keeps endpoint files thin and test-friendly.
