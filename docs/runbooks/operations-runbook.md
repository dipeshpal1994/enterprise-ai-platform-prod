# Complete Local Operations Runbook

This runbook is the end-to-end guide for installing, running, verifying, and
manually testing the Enterprise AI Platform locally.

It covers the implemented Phase 1-10 platform:

- FastAPI API
- PostgreSQL
- Alembic migrations
- JWT authentication
- RBAC
- projects
- agents
- RAG document ingestion and search
- background jobs
- MCP tools
- metrics and request IDs
- Redis/Kafka/Qdrant/OpenAI/OpenTelemetry adapter modes
- Docker, Kubernetes, Terraform verification

## Production Readiness Checklist

Before pushing or deploying, verify:

```bash
git status --short
git ls-files venv .venv
git grep -n -I -E 'OPENAI_API_KEY=[A-Za-z0-9]|AWS_SECRET_ACCESS_KEY|PRIVATE KEY|BEGIN RSA|BEGIN OPENSSH|ghp_|sk-[A-Za-z0-9]' -- . ':!venv' ':!.venv'
```

Expected:

- no tracked virtual environment files
- no real secrets
- only placeholder values in committed examples

See `docs/production-readiness.md` for the complete release gate.

## 1. Prerequisites

Install:

- Python 3.12
- Docker
- Docker Compose
- PostgreSQL client tools, optional but useful
- Make

Verify:

```bash
python3.12 --version
docker --version
docker compose version
make --version
```

## 2. Repository Setup

From the repository root:

```bash
cd "/Users/dipeshpal/My Files/B-Drive/Career/Job/PYPROJ/enterprise-ai-platform-prod"
python3.12 -m venv venv
source venv/bin/activate
pip install -e ".[dev,all]"
cp .env.example .env
```

For deterministic local mode, keep these values in `.env`:

```text
REDIS_ENABLED=false
KAFKA_ENABLED=false
QDRANT_ENABLED=false
OTEL_ENABLED=false
LLM_PROVIDER=local
```

This mode requires only PostgreSQL for the full automated test suite.

## 3. Start Local Dependencies

Start PostgreSQL, Redis, and Qdrant containers:

```bash
docker compose up -d postgres redis qdrant
```

Check containers:

```bash
docker compose ps
```

PostgreSQL is exposed locally on port `5433`.

## 4. Create Databases

If databases do not already exist:

```bash
createdb -h localhost -p 5433 -U postgres enterprise_ai
createdb -h localhost -p 5433 -U postgres enterprise_ai_test
```

If they already exist, those commands may report duplicates. That is fine.

## 5. Apply Migrations

```bash
venv/bin/alembic upgrade head
venv/bin/alembic current
```

Inspect migration history:

```bash
venv/bin/alembic history
```

## 6. Verify Code Health

Run the complete local verification suite:

```bash
venv/bin/ruff format .
venv/bin/ruff check .
venv/bin/mypy app
venv/bin/pytest -v
```

Expected:

```text
ruff check: passed
mypy app: passed
pytest: all tests passed
```

## 7. Start The API

```bash
venv/bin/uvicorn app.main:app --reload
```

Open:

```text
http://localhost:8000/docs
http://localhost:8000/redoc
http://localhost:8000/openapi.json
```

## 8. Basic Runtime Checks

Health:

```bash
curl -s http://localhost:8000/health
```

Metrics:

```bash
curl -s http://localhost:8000/api/v1/metrics
```

Expected metrics include:

```text
http_requests_total
http_errors_total
```

Check request ID header:

```bash
curl -i http://localhost:8000/health
```

Expected response header:

```text
x-request-id: <uuid>
```

## 9. Authentication Flow

Register:

```bash
curl -s -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "local.user@example.com",
    "password": "Password123!",
    "full_name": "Local User"
  }'
```

Login and store tokens:

```bash
ACCESS_TOKEN=$(curl -s -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "local.user@example.com",
    "password": "Password123!"
  }' | python -c "import json,sys; print(json.load(sys.stdin)['access_token'])")
```

Verify current user:

```bash
curl -s http://localhost:8000/api/v1/auth/me \
  -H "Authorization: Bearer ${ACCESS_TOKEN}"
```

Refresh token manually:

```bash
REFRESH_TOKEN=$(curl -s -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "local.user@example.com",
    "password": "Password123!"
  }' | python -c "import json,sys; print(json.load(sys.stdin)['refresh_token'])")

curl -s -X POST http://localhost:8000/api/v1/auth/refresh \
  -H "Content-Type: application/json" \
  -d "{\"refresh_token\":\"${REFRESH_TOKEN}\"}"
```

## 10. Project Flow

Create project and store ID:

```bash
PROJECT_ID=$(curl -s -X POST http://localhost:8000/api/v1/projects \
  -H "Authorization: Bearer ${ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Local Enterprise AI",
    "description": "Local end-to-end test project"
  }' | python -c "import json,sys; print(json.load(sys.stdin)['id'])")
```

List projects:

```bash
curl -s "http://localhost:8000/api/v1/projects?page=1&page_size=20" \
  -H "Authorization: Bearer ${ACCESS_TOKEN}"
```

Search projects:

```bash
curl -s "http://localhost:8000/api/v1/projects?search=Enterprise" \
  -H "Authorization: Bearer ${ACCESS_TOKEN}"
```

Update project:

```bash
curl -s -X PUT "http://localhost:8000/api/v1/projects/${PROJECT_ID}" \
  -H "Authorization: Bearer ${ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Local Enterprise AI Platform",
    "description": "Updated local project",
    "status": "ACTIVE"
  }'
```

Retrieve project:

```bash
curl -s "http://localhost:8000/api/v1/projects/${PROJECT_ID}" \
  -H "Authorization: Bearer ${ACCESS_TOKEN}"
```

## 11. Agent Flow

Create an active agent:

```bash
AGENT_ID=$(curl -s -X POST http://localhost:8000/api/v1/agents \
  -H "Authorization: Bearer ${ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -d "{
    \"project_id\": ${PROJECT_ID},
    \"name\": \"Local Assistant\",
    \"description\": \"Agent smoke test\",
    \"agent_type\": \"ASSISTANT\",
    \"system_prompt\": \"You are a concise enterprise assistant.\",
    \"configuration\": {}
  }" | python -c "import json,sys; print(json.load(sys.stdin)['id'])")
```

Activate the agent:

```bash
curl -s -X PUT "http://localhost:8000/api/v1/agents/${AGENT_ID}" \
  -H "Authorization: Bearer ${ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "ACTIVE"
  }'
```

List agents:

```bash
curl -s "http://localhost:8000/api/v1/agents?project_id=${PROJECT_ID}" \
  -H "Authorization: Bearer ${ACCESS_TOKEN}"
```

Execute agent:

```bash
curl -s -X POST "http://localhost:8000/api/v1/agents/${AGENT_ID}/execute" \
  -H "Authorization: Bearer ${ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "input": "Summarize this platform in one sentence.",
    "context": {
      "source": "local-runbook"
    }
  }'
```

## 12. RAG Document Flow

Ingest a document:

```bash
DOCUMENT_RESPONSE=$(curl -s -X POST http://localhost:8000/api/v1/documents \
  -H "Authorization: Bearer ${ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -d "{
    \"project_id\": ${PROJECT_ID},
    \"title\": \"Platform Overview\",
    \"source\": \"local-runbook\",
    \"content\": \"Enterprise AI Platform uses FastAPI, PostgreSQL, SQLAlchemy, Alembic, JWT, agents, RAG, MCP, Redis, Kafka, Qdrant, Kubernetes, Terraform, and observability patterns.\"
  }")

echo "${DOCUMENT_RESPONSE}"
```

Store document and job IDs:

```bash
DOCUMENT_ID=$(echo "${DOCUMENT_RESPONSE}" | python -c "import json,sys; print(json.load(sys.stdin)['document']['id'])")
JOB_ID=$(echo "${DOCUMENT_RESPONSE}" | python -c "import json,sys; print(json.load(sys.stdin)['job_id'])")
```

List documents:

```bash
curl -s "http://localhost:8000/api/v1/documents?project_id=${PROJECT_ID}" \
  -H "Authorization: Bearer ${ACCESS_TOKEN}"
```

Get document:

```bash
curl -s "http://localhost:8000/api/v1/documents/${DOCUMENT_ID}" \
  -H "Authorization: Bearer ${ACCESS_TOKEN}"
```

Search documents:

```bash
curl -s -X POST http://localhost:8000/api/v1/documents/search \
  -H "Authorization: Bearer ${ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -d "{
    \"project_id\": ${PROJECT_ID},
    \"query\": \"What technologies does the platform use?\",
    \"top_k\": 5
  }"
```

## 13. Background Job Flow

List jobs:

```bash
curl -s "http://localhost:8000/api/v1/jobs?project_id=${PROJECT_ID}" \
  -H "Authorization: Bearer ${ACCESS_TOKEN}"
```

Get ingestion job:

```bash
curl -s "http://localhost:8000/api/v1/jobs/${JOB_ID}" \
  -H "Authorization: Bearer ${ACCESS_TOKEN}"
```

## 14. MCP Tool Flow

List MCP tools:

```bash
curl -s http://localhost:8000/api/v1/mcp/tools \
  -H "Authorization: Bearer ${ACCESS_TOKEN}"
```

Call health tool:

```bash
curl -s -X POST http://localhost:8000/api/v1/mcp/tools/call \
  -H "Authorization: Bearer ${ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "health",
    "arguments": {
      "source": "runbook"
    }
  }'
```

Call time tool:

```bash
curl -s -X POST http://localhost:8000/api/v1/mcp/tools/call \
  -H "Authorization: Bearer ${ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "time",
    "arguments": {}
  }'
```

## 15. Admin Flow

Create an admin user through registration:

```bash
curl -s -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@example.com",
    "password": "Password123!",
    "full_name": "Admin User"
  }'
```

Promote the user in local PostgreSQL:

```bash
psql -h localhost -p 5433 -U postgres -d enterprise_ai \
  -c "UPDATE users SET role = 'ADMIN' WHERE email = 'admin@example.com';"
```

Login as admin:

```bash
ADMIN_TOKEN=$(curl -s -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@example.com",
    "password": "Password123!"
  }' | python -c "import json,sys; print(json.load(sys.stdin)['access_token'])")
```

Verify admin-only endpoint:

```bash
curl -s http://localhost:8000/api/v1/users/protected \
  -H "Authorization: Bearer ${ADMIN_TOKEN}"
```

List all projects:

```bash
curl -s http://localhost:8000/api/v1/projects/admin/all \
  -H "Authorization: Bearer ${ADMIN_TOKEN}"
```

## 16. Optional Provider Modes

### Redis

```text
REDIS_ENABLED=true
REDIS_URL=redis://localhost:6379/0
```

### Qdrant

```text
QDRANT_ENABLED=true
QDRANT_URL=http://localhost:6333
QDRANT_COLLECTION=enterprise_ai_documents
```

### Kafka

Kafka code is implemented behind an adapter, but `docker-compose.yml` does not
currently start a Kafka broker. Add a broker before enabling:

```text
KAFKA_ENABLED=true
KAFKA_BOOTSTRAP_SERVERS=localhost:9092
```

### OpenAI

```text
LLM_PROVIDER=openai
LLM_MODEL=gpt-4o-mini
OPENAI_API_KEY=<secret>
```

### OpenTelemetry

```text
OTEL_ENABLED=true
OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4318
```

## 17. Docker API Mode

Build and run the full Compose stack:

```bash
docker compose up --build
```

Apply migrations from the host or inside the API container:

```bash
venv/bin/alembic upgrade head
```

or:

```bash
docker compose exec api alembic upgrade head
```

## 18. Kubernetes Manifest Verification

Render manifests:

```bash
kubectl kustomize kubernetes/overlays/dev
kubectl kustomize kubernetes/overlays/prod
```

Apply to a configured cluster:

```bash
kubectl apply -k kubernetes/overlays/dev
```

## 19. Terraform Verification

Initialize and plan the dev environment:

```bash
cd terraform/environments/dev
terraform init
terraform plan
```

Repeat for staging and production once AWS credentials and backend state are
configured.

## 20. Cleanup

Stop containers:

```bash
docker compose down
```

Stop containers and remove volumes:

```bash
docker compose down -v
```

Clean Python artifacts:

```bash
make clean
```

## 21. Troubleshooting

### PostgreSQL connection failure

```bash
docker compose ps postgres
psql -h localhost -p 5433 -U postgres -d enterprise_ai
```

### Migrations out of date

```bash
venv/bin/alembic current
venv/bin/alembic upgrade head
```

### Authentication fails

Confirm the user exists:

```bash
psql -h localhost -p 5433 -U postgres -d enterprise_ai \
  -c "SELECT id, email, is_active, role FROM users;"
```

### Optional provider failure

Return to fallback mode:

```text
REDIS_ENABLED=false
KAFKA_ENABLED=false
QDRANT_ENABLED=false
OTEL_ENABLED=false
LLM_PROVIDER=local
```

Restart the API after changing `.env`.

## 22. Phase 1-10 Context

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
