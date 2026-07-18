# API Guide

This guide explains the normal API flow across the implemented platform.

## 1. Register

```http
POST /api/v1/auth/register
```

```json
{
  "email": "user@example.com",
  "password": "Password123!",
  "full_name": "Example User"
}
```

## 2. Login

```http
POST /api/v1/auth/login
```

The response contains an access token and refresh token.

## 3. Authorize Requests

Use:

```text
Authorization: Bearer <access_token>
```

## 4. Create a Project

```http
POST /api/v1/projects
```

Projects are the ownership boundary for agents, documents, jobs, and RAG.

## 5. Create an Agent

```http
POST /api/v1/agents
```

Agents are scoped to projects. Only active agents can execute.

## 6. Ingest a Document

```http
POST /api/v1/documents
```

The document service validates ownership, creates a background job, chunks
content, creates embeddings, persists chunks, writes through the vector-store
boundary, and stores durable events.

## 7. Search Documents

```http
POST /api/v1/documents/search
```

Search uses the configured vector store when enabled and falls back to persisted
chunk embeddings in local mode.

## 8. Inspect Jobs

```http
GET /api/v1/jobs?project_id=<id>
```

Jobs expose asynchronous workflow status.

## 9. Use MCP Tools

```http
GET /api/v1/mcp/tools
POST /api/v1/mcp/tools/call
```

Current local tools include `health` and `time`.

## 10. Observe Runtime

```http
GET /api/v1/metrics
GET /health
```

Every HTTP response includes an `x-request-id` header.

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
