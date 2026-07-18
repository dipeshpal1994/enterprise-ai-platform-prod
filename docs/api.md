# REST API Summary

This document is the short API summary. The full endpoint reference is
`docs/api/api-reference.md`, and the workflow guide is `docs/api/api-guide.md`.

## Implemented API Groups

- Authentication
- Users
- Projects
- Agents
- Documents and RAG
- Background jobs
- MCP tools
- Metrics
- Health

## Base URL

```text
/api/v1
```

## OpenAPI

```text
http://localhost:8000/docs
```

## Phase Coverage

The API exposes functionality from Phase 1 through Phase 10:

- Phase 1: auth, users, projects, health
- Phase 2: jobs/events exposed through jobs API
- Phase 3: documents and semantic search
- Phase 4: LLM chain boundary through agent execution internals
- Phase 5: graph/supervisor boundary through agent execution
- Phase 6: MCP tool listing and invocation
- Phase 7: AWS deployment foundation documented outside API runtime
- Phase 8: Terraform foundation documented outside API runtime
- Phase 9: Kubernetes deployment foundation documented outside API runtime
- Phase 10: metrics and request observability
