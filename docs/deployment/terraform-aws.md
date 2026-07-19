# Terraform AWS Foundation

Terraform provides the Phase 7 and Phase 8 AWS infrastructure foundation.

## Files

```text
terraform/shared/versions.tf
terraform/modules/network/main.tf
terraform/modules/ecr/main.tf
terraform/environments/dev/main.tf
terraform/environments/dev/variables.tf
terraform/environments/dev/outputs.tf
terraform/environments/staging/main.tf
terraform/environments/staging/variables.tf
terraform/environments/production/main.tf
terraform/environments/production/variables.tf
```

## Current Scope

Implemented:

- AWS provider version constraints
- VPC/network module foundation
- ECR module foundation
- dev environment skeleton
- staging environment skeleton
- production environment skeleton

## Initialize

```bash
cd terraform/environments/dev
terraform init
terraform plan
```

## Production Completion Items

- remote backend and state locking
- IAM roles and policies
- RDS PostgreSQL
- EKS cluster
- S3 document storage
- Secrets Manager
- MSK or managed Kafka alternative
- ElastiCache Redis
- OpenTelemetry collector target
- environment-specific variable files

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

## Production Controls

The Terraform foundation includes production-oriented defaults:

- AWS provider version pinning through `terraform/shared/versions.tf`.
- Environment separation under `terraform/environments/dev`, `staging`, and `production`.
- ECR image scanning on push.
- ECR immutable image tags to prevent accidental tag overwrite.
- ECR AES256 encryption.
- ECR lifecycle policy for untagged image cleanup and tagged image retention.
- VPC DNS support and hostnames enabled.
- Default VPC security group managed as deny-by-default.

Before real deployment, add remote state, state locking, IAM boundaries, private subnets, NAT, RDS, EKS, and environment-specific variables.
