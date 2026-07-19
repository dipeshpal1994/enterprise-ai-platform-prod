# Changelog

All notable changes to this project will be documented in this file.

The project follows an incremental milestone-based development model.

## 0.1.0 - 2026-07-19

### Added

- FastAPI application foundation.
- SQLAlchemy 2.0 async PostgreSQL persistence.
- Alembic migrations.
- JWT and refresh-token authentication.
- RBAC security dependencies.
- Project, agent, document, job, event, RAG, MCP, and observability modules.
- Redis, Kafka, Qdrant, LLM, and OpenTelemetry provider boundaries with local fallbacks.
- Docker, Docker Compose, Kubernetes, Terraform, CI, runbooks, and architecture documentation.
- Full local verification suite with linting, typing, and tests.

### Production Hygiene

- Virtual environments and local secrets are ignored.
- Repository policy files document contribution and security expectations.
- Docker image runs as a non-root user and includes a health check.
