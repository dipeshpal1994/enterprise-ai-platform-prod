# Local Provider Integrations

This document is the source of truth for optional local and provider-backed
integrations used across Phases 2-10.

## Default Mode

The default mode is fully local and deterministic:

```text
REDIS_ENABLED=false
KAFKA_ENABLED=false
QDRANT_ENABLED=false
OTEL_ENABLED=false
LLM_PROVIDER=local
```

Only PostgreSQL is required for the full test suite.

## Redis

Phase:

```text
Phase 2
```

Files:

```text
app/redis/cache.py
app/redis/__init__.py
```

Default implementation:

```text
InMemoryCache
```

Provider implementation:

```text
RedisCache
```

Enable:

```text
REDIS_ENABLED=true
REDIS_URL=redis://localhost:6379/0
```

## Kafka

Phase:

```text
Phase 2
```

Files:

```text
app/kafka/publisher.py
app/workers/event_publisher.py
```

Default implementation:

```text
NoopEventPublisher
```

Provider implementation:

```text
KafkaEventPublisher
```

Enable:

```text
KAFKA_ENABLED=true
KAFKA_BOOTSTRAP_SERVERS=localhost:9092
```

## Qdrant

Phase:

```text
Phase 3
```

Files:

```text
app/vectorstores/qdrant.py
app/services/document_service.py
```

Default implementation:

```text
InMemoryVectorStore
```

Provider implementation:

```text
QdrantVectorStore
```

Enable:

```text
QDRANT_ENABLED=true
QDRANT_URL=http://localhost:6333
QDRANT_COLLECTION=enterprise_ai_documents
VECTOR_DIMENSIONS=64
```

## LLM Provider

Phases:

```text
Phase 4
Phase 5
```

Files:

```text
app/agents/llm.py
app/agents/chains.py
app/agents/workflows.py
```

Default implementation:

```text
LocalLLMClient
```

Provider implementation:

```text
OpenAIChatClient
```

Enable:

```text
LLM_PROVIDER=openai
LLM_MODEL=gpt-4o-mini
OPENAI_API_KEY=<secret>
```

## OpenTelemetry

Phase:

```text
Phase 10
```

Files:

```text
app/observability/tracing.py
app/core/lifespan.py
```

Enable:

```text
OTEL_ENABLED=true
OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4318
```

## Testing

Provider factories are tested in local fallback mode:

```text
tests/unit/test_platform_integrations.py
```

Live provider integration tests should be added only when CI provides those
services.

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
