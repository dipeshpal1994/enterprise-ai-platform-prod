# API Reference

Base prefix:

```text
/api/v1
```

Interactive OpenAPI docs:

```text
http://localhost:8000/docs
```

## Authentication

| Method | Path | Auth | Purpose |
| --- | --- | --- | --- |
| POST | `/auth/register` | Public | Register a new user |
| POST | `/auth/login` | Public | Login with JSON credentials |
| POST | `/auth/token` | Public | OAuth2 password login for Swagger |
| POST | `/auth/refresh` | Public | Refresh an access token |
| GET | `/auth/me` | User | Return current authenticated user |

## Users

| Method | Path | Auth | Purpose |
| --- | --- | --- | --- |
| GET | `/users/protected` | Admin | Validate admin-only access |

## Projects

| Method | Path | Auth | Purpose |
| --- | --- | --- | --- |
| POST | `/projects` | User | Create an AI project |
| GET | `/projects` | User | List owned projects with search, status, and pagination |
| GET | `/projects/admin/all` | Admin | List all projects |
| GET | `/projects/{project_id}` | User | Retrieve an owned project |
| PUT | `/projects/{project_id}` | User | Update an owned project |
| DELETE | `/projects/{project_id}` | Admin | Delete any project |

## Agents

| Method | Path | Auth | Purpose |
| --- | --- | --- | --- |
| POST | `/agents` | User | Create a project-scoped AI agent |
| GET | `/agents` | User | List agents by project |
| GET | `/agents/{agent_id}` | User | Retrieve an agent |
| PUT | `/agents/{agent_id}` | User | Update an agent |
| DELETE | `/agents/{agent_id}` | User | Delete an agent |
| POST | `/agents/{agent_id}/execute` | User | Execute an active agent |

## Documents and RAG

| Method | Path | Auth | Purpose |
| --- | --- | --- | --- |
| POST | `/documents` | User | Ingest and index document content |
| GET | `/documents` | User | List documents by project |
| GET | `/documents/{document_id}` | User | Retrieve a document |
| POST | `/documents/search` | User | Semantic search over indexed chunks |

## Background Jobs

| Method | Path | Auth | Purpose |
| --- | --- | --- | --- |
| GET | `/jobs` | User | List project jobs |
| GET | `/jobs/{job_id}` | User | Retrieve a job |

## MCP

| Method | Path | Auth | Purpose |
| --- | --- | --- | --- |
| GET | `/mcp/tools` | User | List MCP tool definitions |
| POST | `/mcp/tools/call` | User | Invoke an MCP tool |

## Observability

| Method | Path | Auth | Purpose |
| --- | --- | --- | --- |
| GET | `/metrics` | Public | Prometheus-compatible metrics |
| GET | `/health` | Public | Application health |

## Error Model

Domain exceptions inherit from the application exception hierarchy and are
converted to JSON responses by global exception handlers.

Common status codes:

- `400` validation/business input error
- `401` authentication failure
- `403` authorization failure
- `404` resource not found
- `409` duplicate or invalid lifecycle transition
- `422` request schema validation failure
- `500` unexpected server error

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
