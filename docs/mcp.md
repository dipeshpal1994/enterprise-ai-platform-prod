# Model Context Protocol

The MCP subsystem provides a local tool registry and HTTP API that models the
tool discovery and invocation pattern expected from enterprise MCP workflows.

## Phase Coverage

- Phase 6 introduced MCP schemas, registry, server factory, metadata, and API.
- Phase 5 agent workflows can later call MCP tools through this boundary.
- Phase 10 observes MCP API requests through metrics and request IDs.

## Current Tools

| Tool | Description |
| --- | --- |
| `health` | Returns MCP server health information |
| `time` | Returns current server timestamp |

## API

```text
GET  /api/v1/mcp/tools
POST /api/v1/mcp/tools/call
```

Example call:

```json
{
  "name": "health",
  "arguments": {
    "source": "manual-test"
  }
}
```

## Implementation Files

```text
app/mcp/schemas.py
app/mcp/registry.py
app/mcp/server.py
app/api/v1/endpoints/mcp.py
```

## Tests

```text
tests/api/test_mcp.py
tests/unit/test_platform_integrations.py
```

## Production Extension

The local registry is intentionally simple and testable. A production MCP
deployment can add official MCP server/client transport, external tool
authentication, audit logging, and enterprise system adapters behind this
boundary.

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
