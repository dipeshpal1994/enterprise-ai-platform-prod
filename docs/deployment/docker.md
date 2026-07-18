# Docker Deployment

Docker supports local execution for the API and primary local dependencies.

## Phase Coverage

- Phase 1 API runtime
- Phase 2 Redis container support
- Phase 3 Qdrant container support
- Phase 9 deployment alignment with Kubernetes container runtime

## Files

```text
Dockerfile
docker-compose.yml
.dockerignore
```

## Build Image

```bash
docker build -t enterprise-ai-platform:local .
```

## Run Local Stack

```bash
docker compose up --build
```

Services:

- `api`
- `postgres`
- `redis`
- `qdrant`

## Optional Provider Flags

To use the Redis and Qdrant containers from the application:

```text
REDIS_ENABLED=true
QDRANT_ENABLED=true
```

Kafka is implemented through an adapter boundary. Add a Kafka broker service to
Compose before enabling:

```text
KAFKA_ENABLED=true
```

## Health

```text
http://localhost:8000/health
http://localhost:8000/docs
http://localhost:8000/api/v1/metrics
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
