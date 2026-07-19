# Kubernetes Deployment

Kubernetes manifests provide the Phase 9 orchestration foundation for the API workload.

## Files

```text
kubernetes/base/deployment.yaml
kubernetes/base/service.yaml
kubernetes/base/configmap.yaml
kubernetes/base/secret.yaml
kubernetes/base/hpa.yaml
kubernetes/base/kustomization.yaml
kubernetes/overlays/dev/kustomization.yaml
kubernetes/overlays/prod/kustomization.yaml
```

## Base Manifest Responsibilities

- `deployment.yaml`: API deployment, environment injection, readiness probe, liveness probe.
- `service.yaml`: Cluster service for the API.
- `configmap.yaml`: non-sensitive runtime configuration.
- `secret.yaml`: example-only placeholder secrets.
- `hpa.yaml`: autoscaling foundation.
- `kustomization.yaml`: base manifest composition.

## Render

```bash
kubectl kustomize kubernetes/overlays/dev
kubectl kustomize kubernetes/overlays/prod
```

## Apply

```bash
kubectl apply -k kubernetes/overlays/dev
```

## Runtime Assumptions

The manifests deploy the API workload and assume environment-specific PostgreSQL and optional provider connection values are supplied through ConfigMaps and Secrets.

`kubernetes/base/secret.yaml` contains local/example placeholders only:

```text
SECRET_KEY=change-me
POSTGRES_PASSWORD=postgres
OPENAI_API_KEY=
```

Do not deploy those values to a real environment. Replace them through one of:

- External Secrets Operator
- Sealed Secrets
- cloud secret manager integration
- CI/CD secret injection
- manually created namespace secrets for controlled non-production clusters

## Workload Security

The API deployment now includes production-oriented workload controls:

- pod-level `runAsNonRoot`, UID/GID, and `fsGroup`
- container-level `allowPrivilegeEscalation: false`
- dropped Linux capabilities
- read-only root filesystem
- CPU and memory requests/limits
- rolling update strategy with zero unavailable pods
- PodDisruptionBudget with `minAvailable: 1`

## Health Probes

The deployment probes call:

```text
/api/v1/health
```

Readiness protects traffic routing. Liveness protects process recovery.

## Image Policy

The base manifest currently uses:

```text
enterprise-ai-platform:latest
```

For production, use immutable image references such as:

```text
registry.example.com/enterprise-ai-platform:<git-sha>
```

## Production Completion Items

- ingress controller
- TLS certificates
- external secret provider
- migration job
- pod disruption budget: implemented in `kubernetes/base/pdb.yaml`
- network policies
- environment-specific resource requests and limits
- immutable image promotion policy
- observability collector routing
- alerting for readiness failures, restart loops, latency, and errors

## Verification

```bash
kubectl kustomize kubernetes/overlays/dev
kubectl kustomize kubernetes/overlays/prod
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
