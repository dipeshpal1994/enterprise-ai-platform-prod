# AI Projects

AI projects are the primary business container in the platform.

## Phase Coverage

- Phase 1 introduced project CRUD, ownership, repository/service boundaries,
  pagination, filtering, and RBAC.
- Later phases attach agents, documents, jobs, events, and RAG workflows to
  projects.

## Responsibilities

Projects provide:

- user ownership boundary
- authorization boundary
- parent resource for agents
- parent resource for documents
- parent resource for background jobs
- future parent resource for evaluations and deployments

## Data Model

Model:

```text
app/models/ai_project.py
```

Fields:

- `id`
- `owner_id`
- `name`
- `description`
- `status`
- `created_at`
- `updated_at`

Status values:

| Status | Meaning |
| --- | --- |
| `DRAFT` | Project is newly created |
| `ACTIVE` | Project is in use |
| `ARCHIVED` | Project is retained but inactive |

## API

```text
POST   /api/v1/projects
GET    /api/v1/projects
GET    /api/v1/projects/admin/all
GET    /api/v1/projects/{project_id}
PUT    /api/v1/projects/{project_id}
DELETE /api/v1/projects/{project_id}
```

## Authorization

Regular users can create, read, update, and list their own projects.
Administrators can list and delete any project.

## Implementation Files

```text
app/api/v1/endpoints/projects.py
app/services/project_service.py
app/repositories/project_repository.py
app/schemas/project.py
app/models/ai_project.py
```

## Tests

```text
tests/api/test_projects.py
tests/services/test_project_service.py
tests/repositories/test_project_repository.py
```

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
