# RAG and Document Ingestion

## Overview

The RAG foundation supports project-scoped document ingestion, deterministic
local embeddings, chunk storage, and semantic search.

## Endpoints

```text
POST /api/v1/documents
GET  /api/v1/documents?project_id={project_id}
GET  /api/v1/documents/{document_id}
POST /api/v1/documents/search
```

## Flow

```text
Document API
  |
  v
DocumentService
  |
  +--> Project ownership validation
  +--> Background job creation
  +--> Text chunking
  +--> Local embedding generation
  +--> DocumentChunk persistence
  +--> Durable platform events
```

The current embedding implementation is deterministic and local. Qdrant or
another vector database can be added behind the same service boundary later.
