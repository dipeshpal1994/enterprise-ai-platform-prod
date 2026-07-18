# Kubernetes Deployment

Kubernetes manifests provide the Phase 9 orchestration foundation.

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

The manifests deploy the API workload and assume environment-specific
PostgreSQL and optional provider connection values are supplied through
ConfigMaps and Secrets.

## Production Completion Items

- ingress controller
- TLS certificates
- external secret provider
- migration job
- pod disruption budget
- network policies
- environment-specific resource requests and limits
- observability sidecars or collector routing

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
