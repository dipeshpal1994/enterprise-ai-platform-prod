# Terraform AWS Foundation

Terraform code lives under:

```text
terraform/
```

## Layout

```text
terraform/shared
terraform/modules/network
terraform/modules/ecr
terraform/environments/dev
terraform/environments/staging
terraform/environments/production
```

## Current Scope

Implemented:

- AWS provider constraints
- network module foundation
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

## Production Follow-Ups

- remote backend
- IAM boundaries
- RDS
- EKS
- S3 document storage
- Secrets Manager
- CloudWatch/OpenTelemetry collector target
- environment-specific variable files
