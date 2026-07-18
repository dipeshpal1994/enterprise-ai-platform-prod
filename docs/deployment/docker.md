# Docker Deployment

The repository includes a production-oriented Dockerfile and a local
Docker Compose environment.

## Build

```bash
docker build -t enterprise-ai-platform:local .
```

## Run With Compose

```bash
docker compose up --build
```

Services:

- API
- PostgreSQL
- Redis
- Qdrant

Kafka is represented in code through an adapter boundary and can be added to
Compose when live broker workflows are needed.

## Local API

```text
http://localhost:8000/docs
```

## Notes

The application defaults keep optional providers disabled. To use Redis or
Qdrant containers from Compose, enable the corresponding flags in `.env`.
