# Background Jobs and Events

## Overview

The background job foundation tracks asynchronous work and stores durable
platform events that can later be published to Kafka.

## Endpoints

```text
GET /api/v1/jobs?project_id={project_id}
GET /api/v1/jobs/{job_id}
```

## Current Components

- `BackgroundJob` ORM model
- `PlatformEvent` ORM model
- `JobRepository`
- `EventRepository`
- `JobService`
- `EventService`
- `BackgroundTaskDispatcher`
- `NoopEventPublisher`
- `InMemoryCache`

## Future Integration

Redis and Kafka are represented by local abstractions for now. Later milestones
can replace those implementations with real infrastructure clients without
changing API or service contracts.
