# Background Jobs and Events

The background job subsystem records asynchronous work and durable platform
events. It supports local deterministic execution and opt-in Kafka publishing.

## Phase Coverage

- Phase 2 introduced Redis/Kafka boundaries, background jobs, durable events,
  dispatcher primitives, and event publisher adapters.
- Phase 3 uses jobs/events during document ingestion.
- Phase 10 exposes request observability around job APIs.

## API

```text
GET /api/v1/jobs?project_id={project_id}
GET /api/v1/jobs/{job_id}
```

## Data Models

```text
app/models/background_job.py
app/models/platform_event.py
```

## Components

```text
app/services/job_service.py
app/services/event_service.py
app/repositories/job_repository.py
app/repositories/event_repository.py
app/workers/dispatcher.py
app/workers/event_publisher.py
app/kafka/publisher.py
app/redis/cache.py
```

## Kafka Strategy

Default mode:

```text
KAFKA_ENABLED=false
```

uses `NoopEventPublisher`.

Provider mode:

```text
KAFKA_ENABLED=true
KAFKA_BOOTSTRAP_SERVERS=localhost:9092
```

uses `KafkaEventPublisher` loaded dynamically through `aiokafka`.

## Redis Strategy

Default mode:

```text
REDIS_ENABLED=false
```

uses `InMemoryCache`.

Provider mode:

```text
REDIS_ENABLED=true
REDIS_URL=redis://localhost:6379/0
```

uses `RedisCache`.

## Event Flow

```text
Service workflow
  |
JobService / EventService
  |
PostgreSQL durable record
  |
EventPublisher
  |
Kafka or No-op local publisher
```

## Tests

```text
tests/api/test_jobs.py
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
