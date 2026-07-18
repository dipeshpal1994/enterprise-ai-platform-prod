# RAG and Document Ingestion

The RAG subsystem ingests project-scoped documents, chunks text, generates
embeddings, stores chunks, writes vectors through the vector-store boundary,
and supports semantic search.

## Phase Coverage

- Phase 3 implemented document ingestion, chunking, embeddings, and semantic
  search.
- Phase 2 supports background jobs and durable events emitted during ingestion.
- Phase 4/5 can consume retrieval output through chains and agent workflows.
- Phase 10 observes requests and ingestion/search API behavior.

## API

```text
POST /api/v1/documents
GET  /api/v1/documents?project_id={project_id}
GET  /api/v1/documents/{document_id}
POST /api/v1/documents/search
```

## Ingestion Flow

```text
Document API
  |
DocumentService
  |
Project ownership validation
  |
BackgroundJob created
  |
Document persisted as PROCESSING
  |
TextChunker
  |
LocalEmbeddingService
  |
DocumentChunk persisted
  |
VectorStore.upsert
  |
Document marked INDEXED
  |
Job marked SUCCEEDED
  |
PlatformEvent persisted/published
```

## Vector Store Strategy

Default mode:

```text
QDRANT_ENABLED=false
```

uses `InMemoryVectorStore` and persisted PostgreSQL chunk embeddings.

Provider mode:

```text
QDRANT_ENABLED=true
QDRANT_URL=http://localhost:6333
QDRANT_COLLECTION=enterprise_ai_documents
```

uses the Qdrant adapter.

## Implementation Files

```text
app/api/v1/endpoints/documents.py
app/services/document_service.py
app/repositories/document_repository.py
app/models/document.py
app/rag/chunking.py
app/rag/embeddings.py
app/vectorstores/qdrant.py
app/schemas/document.py
```

## Tests

```text
tests/api/test_documents.py
tests/services/test_document_service.py
tests/repositories/test_document_repository.py
tests/unit/test_platform_integrations.py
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
