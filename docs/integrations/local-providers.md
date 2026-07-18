# Local Provider Integrations

The project supports optional real providers while remaining fully runnable in
offline local mode.

## Default Offline-Safe Mode

```text
REDIS_ENABLED=false
KAFKA_ENABLED=false
QDRANT_ENABLED=false
OTEL_ENABLED=false
LLM_PROVIDER=local
```

This mode uses:

- in-memory cache
- no-op Kafka publisher
- in-memory vector store
- deterministic local LLM client
- disabled OpenTelemetry exporter

## Redis

Enable Redis:

```text
REDIS_ENABLED=true
REDIS_URL=redis://localhost:6379/0
```

Adapter:

```text
app/redis/cache.py
```

## Kafka

Enable Kafka:

```text
KAFKA_ENABLED=true
KAFKA_BOOTSTRAP_SERVERS=localhost:9092
```

Adapter:

```text
app/kafka/publisher.py
```

Durable events are still stored in PostgreSQL before publication.

## Qdrant

Enable Qdrant:

```text
QDRANT_ENABLED=true
QDRANT_URL=http://localhost:6333
QDRANT_COLLECTION=enterprise_ai_documents
VECTOR_DIMENSIONS=64
```

Adapter:

```text
app/vectorstores/qdrant.py
```

## OpenAI

Enable OpenAI:

```text
LLM_PROVIDER=openai
LLM_MODEL=gpt-4o-mini
OPENAI_API_KEY=<secret>
```

Adapter:

```text
app/agents/llm.py
```

## OpenTelemetry

Enable tracing:

```text
OTEL_ENABLED=true
OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4318
```

Adapter:

```text
app/observability/tracing.py
```
