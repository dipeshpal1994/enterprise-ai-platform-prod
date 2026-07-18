# Milestone 4: Authentication and Authorization

Milestone 4 delivered the authentication and RBAC foundation used by all later
phases.

## Implemented Features

- User registration
- JSON login
- OAuth2 password login for Swagger
- Access tokens
- Refresh tokens
- Current user endpoint
- Password hashing with bcrypt
- Password validation
- JWT manager
- Refresh token manager
- User repository integration
- Auth service
- Active-user dependency
- Role-based permission dependencies

## Roles

- `USER`
- `ADMIN`
- `SUPERUSER`

## Key Files

```text
app/api/v1/endpoints/auth.py
app/core/security/
app/core/exceptions/auth.py
app/models/user.py
app/repositories/user_repository.py
app/services/auth_service.py
app/services/user_service.py
app/schemas/auth.py
app/schemas/token.py
```

## Tests

```text
tests/test_auth_api.py
tests/unit/core/security/test_jwt.py
tests/unit/security/test_password_hasher.py
tests/unit/security/test_password_validator.py
```

## Status

Complete and used by projects, agents, documents, jobs, and MCP endpoints.

## Phase 1-10 Context

- Phase 1: backend foundation, authentication, database, repositories, services, REST APIs, tests, and docs.
- Phase 2: Redis/Kafka abstractions, durable events, and worker foundations.
- Phase 3: document ingestion, RAG chunking, embeddings, semantic search, and vector-store boundary.
- Phase 4: LangChain-compatible prompt, chain, and LLM provider boundaries.
- Phase 5: LangGraph-compatible graph, supervisor, checkpoint, and agent execution boundaries.
- Phase 6: MCP-style tool registry, metadata, and invocation API.
- Phase 7: AWS deployment foundation.
- Phase 8: Terraform module and environment foundation.
- Phase 9: Kubernetes manifests and overlays.
- Phase 10: structured logging, request IDs, metrics, and optional OpenTelemetry.
