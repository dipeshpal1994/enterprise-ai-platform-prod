# Enterprise AI Platform Project Context

This document is the living project context for the Enterprise AI Platform.
It exists so Codex, ChatGPT, and human contributors can continue the project
without needing access to any previous conversation history.

When starting a new Codex session, read this file before making changes.

Current repository root:

```text
/Users/dipeshpal/enterprise-ai-platform
```

Last updated:

```text
2026-07-18
```

Current phase status:

```text
Phase 1 - Backend Foundation: Complete
Phase 2 - Redis and Kafka Foundations: Complete
Phase 3 - Enterprise RAG Foundations: Complete
Phase 4 - LangChain Foundations: Complete
Phase 5 - LangGraph Foundations: Complete
Phase 6 - MCP Foundations: Complete
Phase 7 - AWS Deployment Foundation: Complete
Phase 8 - Terraform Foundation: Complete
Phase 9 - Kubernetes Foundation: Complete
Phase 10 - Observability Foundation: Complete
```

## 1. Project Vision

Enterprise AI Platform is a production-grade FastAPI backend project intended
to demonstrate modern backend engineering, cloud-native architecture, and
enterprise AI platform capabilities.

The project is not intended to be a tutorial repository. It should resemble a
real enterprise service that could evolve into an internal AI assistant for an
organization.

Long-term platform capabilities include:

- User authentication and authorization
- AI project management
- Enterprise document ingestion
- Retrieval-Augmented Generation
- Vector database search
- Multi-agent orchestration
- LangChain workflows
- LangGraph supervisor agents
- Model Context Protocol integrations
- Redis caching
- Kafka event processing
- Background workers
- Observability with structured logging, metrics, and traces
- Docker, Kubernetes, Terraform, and AWS deployment
- CI/CD and production documentation

The repository should be suitable for Senior Backend Engineer, AI Engineer,
AI Platform Engineer, or Staff Engineer portfolio review.

## 2. Architecture Overview

The project follows a layered architecture with strong separation of concerns.

```text
Client
  |
  v
FastAPI API Layer
  |
  v
Service Layer
  |
  v
Repository Layer
  |
  v
SQLAlchemy Async ORM
  |
  v
PostgreSQL
```

Future AI workflows extend this architecture:

```text
Client
  |
  v
FastAPI API Gateway
  |
  v
Application Service
  |
  +-------------------+
  |                   |
  v                   v
Repository Layer      LangGraph Supervisor
  |                   |
  v                   v
PostgreSQL            Specialized AI Agents
                      |
                      +-------------------+
                      |                   |
                      v                   v
                    RAG Pipeline          MCP Tools
                      |                   |
                      v                   v
                    Vector DB             Enterprise APIs
                      |
                      v
                    LLM Provider
```

Current implemented backend modules include:

- FastAPI application bootstrap
- Versioned API router under `/api/v1`
- Health endpoints
- Authentication endpoints
- User endpoints
- AI project endpoints
- Pydantic settings
- Structured logging with `structlog`
- SQLAlchemy async engine and sessions
- Alembic migrations
- User model
- AI project model
- AI agent model
- Document ingestion
- Document chunking
- Local embeddings
- Semantic document search
- Background jobs
- Durable platform events
- Repository layer
- Service layer
- JWT access tokens
- Refresh tokens
- Password hashing
- Role-based access control
- Unit, service, repository, API, and migration-related tests

## 3. Repository Structure

Current important repository structure:

```text
enterprise-ai-platform/
├── alembic/
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
│       ├── 368ec4f98ba4_create_users_table.py
│       ├── bfeefb65127e_add_user_role.py
│       └── 41ab0c3fa746_create_ai_projects_table.py
├── app/
│   ├── api/
│   │   ├── router.py
│   │   └── v1/
│   │       ├── router.py
│   │       └── endpoints/
│   │           ├── agents.py
│   │           ├── auth.py
│   │           ├── health.py
│   │           ├── projects.py
│   │           └── users.py
│   ├── core/
│   │   ├── config/
│   │   │   └── settings.py
│   │   ├── enums/
│   │   │   ├── agent_status.py
│   │   │   ├── agent_type.py
│   │   │   └── project_status.py
│   │   ├── exceptions/
│   │   │   ├── agent.py
│   │   │   ├── auth.py
│   │   │   ├── base.py
│   │   │   ├── project.py
│   │   │   └── user.py
│   │   ├── logging/
│   │   │   ├── config.py
│   │   │   └── logger.py
│   │   ├── security/
│   │   │   ├── dependencies.py
│   │   │   ├── hashing.py
│   │   │   ├── jwt.py
│   │   │   ├── password_validator.py
│   │   │   ├── permissions.py
│   │   │   ├── refresh_token.py
│   │   │   └── roles.py
│   │   ├── exception_handlers.py
│   │   ├── lifespan.py
│   │   ├── middleware.py
│   │   └── openapi.py
│   ├── db/
│   │   ├── base.py
│   │   ├── engine.py
│   │   └── session.py
│   ├── models/
│   │   ├── ai_agent.py
│   │   ├── ai_project.py
│   │   └── user.py
│   ├── repositories/
│   │   ├── agent_repository.py
│   │   ├── project_repository.py
│   │   └── user_repository.py
│   ├── schemas/
│   │   ├── agent.py
│   │   ├── auth.py
│   │   ├── pagination.py
│   │   ├── project.py
│   │   └── token.py
│   ├── services/
│   │   ├── agent_service.py
│   │   ├── auth_service.py
│   │   ├── base.py
│   │   ├── dependencies.py
│   │   ├── project_service.py
│   │   ├── user_service.py
│   │   ├── interfaces/
│   │   └── validators/
│   ├── application.py
│   └── main.py
├── docs/
│   ├── PROJECT_CONTEXT.md
│   ├── api.md
│   ├── architecture.md
│   ├── projects.md
│   ├── database/
│   │   └── migration-guide.md
│   ├── development/
│   │   └── milestone-01-verification.md
│   └── milestones/
│       └── milestone_4.md
├── tests/
│   ├── api/
│   │   └── test_projects.py
│   ├── repositories/
│   │   └── test_project_repository.py
│   ├── services/
│   │   └── test_project_service.py
│   ├── unit/
│   ├── conftest.py
│   ├── test_auth_api.py
│   └── test_health_api.py
├── .env.example
├── Makefile
├── README.md
├── alembic.ini
└── pyproject.toml
```

Reserved package directories currently exist for future milestones:

- `app/agents/`
- `app/rag/`
- `app/vectorstores/`
- `app/workers/`
- `app/kafka/`
- `app/redis/`
- `app/observability/`
- `docker/`
- `kubernetes/`
- `terraform/`

Do not remove these directories. They are intentional placeholders for future
AI, messaging, infrastructure, and observability work.

## 4. Technology Stack

Current stack:

- Python 3.12
- FastAPI
- Uvicorn
- Pydantic v2
- Pydantic Settings
- SQLAlchemy 2.0 async ORM
- Alembic
- PostgreSQL
- psycopg 3
- structlog
- python-jose
- bcrypt
- pytest
- pytest-asyncio
- httpx
- Ruff
- Black
- MyPy strict mode

Planned stack:

- Redis
- Kafka
- Qdrant
- LangChain
- LangGraph
- MCP
- OpenTelemetry
- Prometheus
- Grafana
- LangFuse
- Docker
- Docker Compose
- Kubernetes
- Terraform
- AWS
- GitHub Actions

## 5. Configuration Conventions

Runtime configuration is centralized in:

```text
app/core/config/settings.py
```

The application uses `pydantic-settings` and loads values from `.env`.

Use:

```python
from app.core.config import settings
```

Do not call `os.getenv()` directly from application code unless there is a
strong reason. Configuration should be declared and typed in `Settings`.

Important current settings:

```text
APP_NAME
APP_ENV
DEBUG
API_V1_PREFIX
HOST
PORT
SECRET_KEY
ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES
REFRESH_TOKEN_EXPIRE_DAYS
POSTGRES_HOST
POSTGRES_PORT
POSTGRES_DB
POSTGRES_USER
POSTGRES_PASSWORD
REDIS_HOST
REDIS_PORT
KAFKA_BOOTSTRAP_SERVERS
QDRANT_URL
OTEL_EXPORTER_OTLP_ENDPOINT
LOG_LEVEL
SQLALCHEMY_ECHO
OPENAI_API_KEY
```

The current `.env` used during development commonly maps PostgreSQL to port
`5433`, not the default `5432`:

```text
POSTGRES_HOST=localhost
POSTGRES_PORT=5433
POSTGRES_DB=enterprise_ai
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
```

The `Settings.database_url` property builds:

```text
postgresql+psycopg://<user>:<password>@<host>:<port>/<database>
```

Do not duplicate `DATABASE_URL` unless the codebase is deliberately refactored
to support both URL-based and component-based database configuration.

## 6. Coding Conventions

All Python files should follow these conventions:

- Include a module docstring.
- Use Python 3.12 syntax.
- Use type hints for all public functions and methods.
- Prefer explicit return types.
- Use Google-style docstrings for non-trivial public functions.
- Keep functions small and focused.
- Prefer readable code over clever abstractions.
- Add comments only when they explain why, not obvious what.
- Avoid framework-specific code outside the framework layer.
- Use `ruff`, `black`, and `mypy` before finishing a task.
- Keep changes scoped to the requested task.
- Do not rewrite working code unnecessarily.

Formatting and quality commands:

```bash
ruff check .
ruff format .
mypy app
pytest -v
```

The project uses strict MyPy. Avoid untyped `Any` unless it is genuinely needed.

When using `Depends(...)` in FastAPI endpoint signatures, the repository
currently ignores `ruff` rule `B008` globally. Existing files may still include
`# noqa: B008`. Preserve local style unless doing a planned cleanup.

## 7. Layer Responsibilities

### API Layer

API modules live under:

```text
app/api/v1/endpoints/
```

Responsibilities:

- Define HTTP routes.
- Declare request and response schemas.
- Use FastAPI dependency injection.
- Convert request data into service calls.
- Return Pydantic response models.
- Keep endpoints thin.

API modules should not:

- Instantiate SQLAlchemy sessions manually.
- Run raw SQL.
- Contain business rules.
- Contain persistence logic.
- Hash passwords.
- Create JWT tokens directly.

Some existing API files still map service exceptions to `HTTPException`
locally. This is acceptable for now, but the preferred direction is to use
typed application exceptions and centralized exception handling.

### Service Layer

Service modules live under:

```text
app/services/
```

Responsibilities:

- Implement business use cases.
- Coordinate repository calls.
- Enforce business rules.
- Handle write transactions through repositories.
- Raise domain/application exceptions.
- Emit structured logs for important actions.

Services should not:

- Import FastAPI.
- Raise `HTTPException`.
- Accept `Request` or `Response`.
- Use SQLAlchemy query APIs directly.
- Depend on HTTP status codes.

Current services:

- `app/services/auth_service.py`
- `app/services/user_service.py`
- `app/services/project_service.py`
- `app/services/base.py`
- `app/services/dependencies.py`

The service dependency providers in `app/services/dependencies.py` create
repositories and services from the request-scoped database session.

### Repository Layer

Repository modules live under:

```text
app/repositories/
```

Responsibilities:

- Encapsulate SQLAlchemy persistence operations.
- Execute database queries.
- Add, update, delete, commit, rollback, and refresh ORM entities.
- Provide domain-specific query methods.

Repositories should not:

- Import FastAPI.
- Perform password hashing.
- Generate JWT tokens.
- Enforce HTTP authorization.
- Contain request/response schemas.
- Implement high-level business workflows.

### Model Layer

ORM models live under:

```text
app/models/
```

Current models:

- `app/models/user.py`
- `app/models/ai_project.py`

Models inherit from `BaseModel` in:

```text
app/db/base.py
```

The `BaseModel` provides:

- `id`
- `created_at`
- `updated_at`

### Schema Layer

Pydantic schemas live under:

```text
app/schemas/
```

Responsibilities:

- Request validation.
- Response serialization.
- Pagination response structure.
- Token and authentication payloads.

Schemas should not contain persistence code or business workflows.

## 8. Repository Pattern

The repository pattern isolates persistence from business logic.

Current flow:

```text
FastAPI endpoint
  |
  v
Service dependency provider
  |
  v
Service
  |
  v
Repository
  |
  v
AsyncSession
  |
  v
PostgreSQL
```

Example design:

```python
service = ProjectService(ProjectRepository(session))
```

This construction should happen in:

```text
app/services/dependencies.py
```

Endpoint files should use:

```python
service: ProjectService = Depends(get_project_service)
```

Endpoint files should not contain:

```python
repository = ProjectRepository(session)
service = ProjectService(repository)
```

Repository methods should return ORM entities or `None` where a lookup can
miss. Service methods should convert important missing cases into typed domain
exceptions or clearly documented optional returns.

## 9. Service Pattern

Services inherit from:

```text
app/services/base.py
```

`BaseService` stores the repository as:

```python
self._repository
```

Preserve this private repository convention. Do not switch to
`self.repository` unless the entire service layer is intentionally refactored.

Current service conventions:

- `app/services/auth_service.py` owns registration, authentication, and refresh token workflows.
- `app/services/user_service.py` owns user retrieval and user-related business operations.
- `app/services/project_service.py` owns AI project creation, retrieval, listing, update, and deletion.
- Services should log successful state-changing operations.
- Services should call repository `rollback()` inside broad write failure handlers.
- Services should not commit transactions from API endpoint code.

Current notes:

- `app/services/auth_service.py` uses `UserValidator.ensure_unique()` during registration.
- `app/services/project_service.py` raises typed project exceptions for duplicate, not found, and access denied cases.
- Some validator/interface files exist, but avoid expanding them unless they are immediately useful.

## 10. Domain Exceptions

Current exception modules:

```text
app/core/exceptions/base.py
app/core/exceptions/auth.py
app/core/exceptions/project.py
app/core/exceptions/user.py
```

Important rule:

`AppException` currently accepts a message string. It does not accept a
`status_code` keyword argument.

Correct:

```python
raise ProjectNotFoundException()
```

Incorrect:

```python
raise ProjectNotFoundException(status_code=404)
```

When adding new application exceptions, inspect
`app/core/exceptions/base.py` first and match the existing constructor style.

Do not introduce a parallel exception hierarchy without updating global
exception handling and tests.

Current project exceptions:

- `DuplicateProjectException`
- `ProjectAccessDeniedException`
- `ProjectNotFoundException`

Current auth/user exceptions include:

- `InvalidCredentialsError`
- `InvalidRefreshTokenError`
- `UserAlreadyExistsError`
- `UserInactiveError`
- `UserNotFoundError`

Some newer user exception files may also exist for future service work. Keep
names consistent before using them broadly.

## 11. Authentication Flow

Authentication code lives under:

```text
app/core/security/
app/services/auth_service.py
app/api/v1/endpoints/auth.py
```

Current supported endpoints:

```text
POST /api/v1/auth/register
POST /api/v1/auth/login
POST /api/v1/auth/token
POST /api/v1/auth/refresh
GET  /api/v1/auth/me
```

Registration flow:

```text
Client
  |
  v
POST /api/v1/auth/register
  |
  v
RegisterRequest schema validation
  |
  v
AuthService.register
  |
  v
Normalize email and full name
  |
  v
Password validation
  |
  v
Duplicate email check
  |
  v
Password hashing with bcrypt
  |
  v
UserRepository.create
  |
  v
UserResponse
```

Login flow:

```text
Client
  |
  v
POST /api/v1/auth/login or POST /api/v1/auth/token
  |
  v
AuthService.authenticate
  |
  v
Find user by email
  |
  v
Verify password
  |
  v
Check active user
  |
  v
Create access token and refresh token
  |
  v
TokenResponse
```

Swagger authorization uses:

```text
POST /api/v1/auth/token
```

This endpoint uses `OAuth2PasswordRequestForm`. The `username` field represents
the user's email address.

Access token validation and current user loading are handled in:

```text
app/core/security/dependencies.py
```

Role-based authorization is handled in:

```text
app/core/security/permissions.py
app/core/security/roles.py
```

Current roles:

- `USER`
- `ADMIN`

Use dependency functions such as `require_user` and `require_admin` in API
endpoints. Do not duplicate role checks inside endpoint bodies.

## 12. Database Conventions

Database infrastructure lives under:

```text
app/db/
```

Current files:

- `app/db/base.py`
- `app/db/engine.py`
- `app/db/session.py`

SQLAlchemy conventions:

- Use SQLAlchemy 2.0 typed ORM with `Mapped[...]` and `mapped_column`.
- Use async engine and `AsyncSession`.
- Use deterministic naming conventions in SQLAlchemy metadata.
- Use `BaseModel` for shared `id`, `created_at`, and `updated_at`.
- Use PostgreSQL native enums where appropriate.
- Keep relationships explicit with `back_populates`.
- Use database constraints for uniqueness where appropriate.

Current entities:

```text
users
ai_projects
ai_agents
documents
document_chunks
background_jobs
platform_events
```

Current important enums:

```text
user_role
project_status
agent_type
agent_status
document_status
job_type
job_status
event_type
```

Migration conventions:

- Migrations live under `alembic/versions/`.
- Do not edit already-applied migrations lightly.
- If a migration is wrong and has not been shared/applied elsewhere, it may be fixed.
- If a migration has been applied or shared, create a new migration.
- Always inspect generated migrations before applying them.
- PostgreSQL enum migrations often require explicit `CREATE TYPE` and `DROP TYPE` handling.

Common database commands:

```bash
alembic current
alembic history
alembic upgrade head
alembic downgrade -1
```

Development database connection commonly uses:

```bash
psql -h localhost -p 5433 -U postgres enterprise_ai
```

Testing should not use the development database. Prefer a dedicated test
database, commonly:

```text
enterprise_ai_test
```

## 13. Testing Conventions

Tests live under:

```text
tests/
```

Current test groups:

- `tests/test_health_api.py`
- `tests/test_auth_api.py`
- `tests/api/test_projects.py`
- `tests/repositories/test_project_repository.py`
- `tests/services/test_project_service.py`
- `tests/unit/security/`
- `tests/unit/core/security/`

Testing conventions:

- Use `pytest`.
- Use `pytest-asyncio` for async tests.
- Use `httpx.AsyncClient` with ASGI transport for API tests.
- Use fixtures from `tests/conftest.py`.
- Use a dedicated test database.
- Do not point tests at the development or production database.
- Keep repository tests focused on persistence behavior.
- Keep service tests focused on business behavior.
- Keep API tests focused on request/response and authentication behavior.
- Use reusable fixtures for users, tokens, and projects.
- Do not rely on test execution order.
- If a test expects a project to exist, request the project fixture explicitly.

Important previous issue:

Project listing tests failed when they assumed a project already existed but
did not request the `test_project` fixture. The correct pattern is:

```python
async def test_list_projects(
    db_session,
    test_user,
    test_project,
) -> None:
    ...
```

Do not rely on another test creating data.

Verification commands after meaningful code changes:

```bash
ruff check .
ruff format .
mypy app
pytest -v
```

For documentation-only changes, running the full test suite is optional, but
the final response should state whether tests were run.

## 14. Logging and Observability Conventions

Logging code lives under:

```text
app/core/logging/
```

Use:

```python
from app.core.logging import get_logger
```

Current pattern:

```python
logger = get_logger(__name__)
```

Services should log important successful actions, such as:

- User registered
- User authenticated
- Access token refreshed
- Project created
- Project updated
- Project deleted

Logs should include useful structured fields:

- `user_id`
- `project_id`
- `owner_id`
- `email`
- request identifiers in future middleware

Future observability work will add:

- OpenTelemetry tracing
- Prometheus metrics
- Grafana dashboards
- LangFuse AI observability
- Request IDs
- Trace IDs
- Latency logging
- Cost and token usage tracking

## 15. Milestone Progress

### Milestone 1 - Project Bootstrap

Status: Complete.

Implemented:

- Repository skeleton
- Python package layout
- `pyproject.toml`
- `.gitignore`
- `.editorconfig`
- `.pre-commit-config.yaml`
- `.env.example`
- `Makefile`
- Enterprise `README.md`
- MIT `LICENSE`
- Initial milestone verification checklist

### Milestone 2 - Database Foundation

Status: Complete.

Implemented:

- Pydantic settings
- Structured logging
- Async SQLAlchemy engine
- Async session management
- Declarative base
- Timestamp mixin
- User model
- Alembic initialization
- User migration

### Milestone 3 - FastAPI Bootstrap

Status: Complete.

Implemented:

- Application factory
- Main FastAPI app entrypoint
- Lifespan handling
- API router
- Versioned `/api/v1` routing
- Health endpoints
- OpenAPI configuration
- Middleware foundation
- Exception handler foundation

### Milestone 4 - Authentication

Status: Complete.

Implemented:

- Password hashing with bcrypt
- Password validation
- JWT access token generation and validation
- Refresh token generation and validation
- User registration
- Login endpoint
- OAuth2 token endpoint for Swagger UI
- Current user dependency
- Active user validation
- RBAC roles
- Admin and user permissions
- Authentication tests

### Milestone 5 - AI Project Management

Status: Complete.

Implemented:

- `AIProject` ORM model
- `ProjectStatus` enum
- Project migration
- Project schemas
- Project repository
- Project service
- Project endpoints
- Project creation
- Project retrieval
- Project listing
- Project update
- Project deletion
- Pagination
- Search
- Status filtering
- Ownership checks
- Admin project listing
- Admin project deletion
- Project documentation
- Project repository, service, and API tests

### Milestone 6 - Service Layer Maturity

Status: Complete.

Implemented:

- `app/services/base.py`
- `app/services/dependencies.py`
- `app/services/interfaces/`
- `app/services/validators/`
- Typed project exceptions
- Some user validation support
- Service classes using `BaseService[...]`
- `AuthService` registration uses `UserValidator.ensure_unique()`
- `ProjectService` uses typed project exceptions and structured logs
- `app/api/v1/endpoints/auth.py` injects `AuthService` through `get_auth_service`
- `app/api/v1/endpoints/projects.py` injects `ProjectService` through `get_project_service`
- `app/api/v1/endpoints/projects.py` no longer contains the old admin listing placeholder.
- `app/repositories/project_repository.py` supports administrator project listing.
- `app/services/project_service.py` supports administrator project listing and deletion.
- Tests cover project list-all, duplicate-name rejection, access denial, admin listing, and admin deletion.

Known follow-up:

- `app/services/interfaces/` exists, but concrete services should not inherit
  from interfaces until signatures match actual implementations and MyPy stays
  green.
- Avoid expanding validators unless they clearly remove duplication or
  centralize meaningful business rules.

## 16. Remaining Milestones

The roadmap has been consolidated to reduce unnecessary task fragmentation.
Future milestones should be implemented in as few coherent steps as practical.

### Milestone 7 - AI Agent Framework

Status: Complete.

Implemented:

- `AgentType` enum
- `AgentStatus` enum
- `AIAgent` ORM model
- `ai_agents` Alembic migration
- Agent schemas
- Agent repository
- Agent service
- Agent dependency provider
- Project-to-agent ORM relationship
- Agent repository tests
- Agent service tests
- Basic tool abstraction
- LangChain integration foundation
- LangGraph workflow foundation
- Supervisor agent skeleton
- Agent execution endpoint
- Agent CRUD API endpoints
- Tests and documentation

### Milestone 8 - RAG and Vector Database

Status: Complete.

Implemented:

- Document model
- Document chunk model
- Document upload API
- Document ingestion service
- Chunking pipeline
- Embedding abstraction
- Deterministic local embedding implementation
- Semantic search endpoint
- Search result response model
- Tests and documentation

### Milestone 9 - Background Jobs and Event Processing

Status: Complete.

Implemented:

- Background job model
- Durable platform event model
- Job repository
- Event repository
- Job service
- Event service
- Job status API
- Redis cache abstraction
- Kafka publisher abstraction
- Background worker framework
- Async dispatcher foundation
- Document ingestion events
- Worker tests
- Tests and documentation

### Milestone 10 - Observability and Production Readiness

Status: Foundation complete.

Implemented:

- Observability middleware
- Request timing metrics
- In-memory Prometheus-compatible metrics registry
- `/api/v1/metrics` endpoint
- Tracing abstraction
- Structured logging integration point
- API tests for metrics

### Milestone 11 - Deployment and Infrastructure

Status: Foundation complete.

- Dockerfile
- Docker Compose services for API, PostgreSQL, Redis, and Qdrant
- Kubernetes base manifests
- Kubernetes dev and prod Kustomize overlays
- Terraform AWS provider configuration
- Terraform network and ECR modules
- Terraform dev, staging, and production environment skeletons

### Milestone 12 - CI/CD, Final Testing, and Documentation

Status: Partially complete.

- GitHub Actions
- Lint, type-check, and test workflow
- Project context documentation
- API, architecture, background job, RAG, and agent documentation
- Final README cleanup remains a future polish item
- Portfolio-ready project polish

## 17. Design Decisions

### Use FastAPI With Async SQLAlchemy

FastAPI is used for API development and async request handling. SQLAlchemy 2.0
async APIs are used to keep database I/O compatible with async endpoints.

### Use Pydantic Settings

Configuration is centralized in `app/core/config/settings.py`. This follows
Twelve-Factor App principles and keeps secrets out of source code.

### Use Component-Based Database Configuration

The project currently derives `database_url` from `POSTGRES_*` settings rather
than requiring a single `DATABASE_URL`.

### Use Repositories for Persistence

Repositories isolate SQLAlchemy from services. This keeps business logic easier
to test and reduces coupling to database details.

### Use Services for Business Logic

Services coordinate repositories, validation, security-related business rules,
transactions, and logging. API endpoints should stay thin.

### Use Direct bcrypt Instead of Passlib

The project uses `bcrypt` directly. This avoids compatibility issues that can
occur between newer bcrypt versions and older Passlib integrations.

### Use OAuth2 Password Endpoint for Swagger

`POST /api/v1/auth/token` exists so Swagger UI's Authorize button can obtain
tokens through the standard OAuth2 password flow.

### Keep Interfaces Conservative

Service interfaces were introduced as architecture scaffolding, but they should
not be forced onto concrete services until their method signatures accurately
match implementation behavior and strict MyPy passes.

### Avoid Premature Abstraction

Do not introduce validators, interfaces, managers, or factories unless they are
used immediately and improve clarity. Enterprise code should be maintainable,
not abstract for its own sake.

## 18. Rules Established During Development

These rules should guide all future Codex work on this repository:

- Always inspect the current files before proposing replacements.
- Do not assume the codebase matches earlier chat snippets.
- Use complete file paths in explanations.
- Prefer complete file replacements or exact diffs.
- Do not mention only a class or function name without the file path.
- Implement the largest coherent unit that fits safely in one task.
- Keep each task in a passing state.
- Do not split work unnecessarily.
- Do not introduce architecture that is not immediately used.
- Do not rewrite working code just to make it look different.
- Keep API endpoints thin.
- Keep services free of FastAPI imports.
- Keep repositories focused on persistence.
- Keep migrations deterministic and reviewed.
- Use a dedicated test database.
- Never use the development database for destructive tests.
- Run verification commands after code changes.
- If verification fails, fix the failure before moving to the next task.
- If the user says "All passed", proceed to the next planned task automatically.

## 19. Instructions for Codex

When Codex starts a new session:

1. Read `docs/PROJECT_CONTEXT.md`.
2. Inspect the files related to the requested task.
3. Check for existing implementations before adding new ones.
4. Prefer modifying existing patterns over inventing new architecture.
5. Keep changes scoped to the current milestone task.
6. Use exact file paths in all explanations.
7. Make code changes directly in the repository.
8. Run the relevant verification commands.
9. Fix any failures introduced by the task.
10. Summarize what changed and what was verified.

Recommended inspection commands:

```bash
rg --files app tests docs alembic
rg "ProjectRepository|ProjectService|AuthService|UserService" app tests
rg "TODO|NotImplementedError|ValueError|PermissionError" app tests
```

Standard verification commands:

```bash
ruff check .
ruff format .
mypy app
pytest -v
```

Local integration mode:

```text
REDIS_ENABLED=false
KAFKA_ENABLED=false
QDRANT_ENABLED=false
OTEL_ENABLED=false
LLM_PROVIDER=local
```

Set these flags to `true` only when the corresponding local Docker service or
external provider is available. The default mode is intentionally offline-safe:
Redis falls back to an in-memory cache, Kafka falls back to a no-op publisher,
Qdrant falls back to an in-memory vector store, OpenTelemetry stays disabled,
and LLM calls use a deterministic local client.

Database verification commands when migrations or models change:

```bash
alembic current
alembic history
alembic upgrade head
```

Local server command:

```bash
uvicorn app.main:app --reload
```

Swagger UI:

```text
http://localhost:8000/docs
```

## 20. Current Recommended Next Task

Recommended task:

```text
Provider hardening and deployment rollout
```

Recommended scope:

- Redis, Kafka, Qdrant, OpenAI, and OpenTelemetry adapters are implemented with
  opt-in settings and safe local fallbacks.
- Add live Redis integration tests when Redis is available in CI.
- Add live Kafka broker integration tests when Kafka is available in CI.
- Add live Qdrant integration tests when Qdrant is available in CI.
- Add LangFuse tracing once credentials and target environment are available.
- Add Terraform backend state configuration for the chosen AWS account.
- Add Kubernetes ingress and secrets strategy for the chosen cluster.

After implementation, run:

```bash
ruff check .
ruff format .
mypy app
pytest -v
```

## 21. Definition of Done

A milestone task is done when:

- The implementation matches existing architecture.
- The code is formatted.
- Ruff passes.
- MyPy passes for `app`.
- Pytest passes.
- New behavior has tests when appropriate.
- Documentation is updated when behavior changes.
- No unrelated files are rewritten.
- No known placeholder remains unless explicitly documented.

For documentation-only tasks, done means:

- The document exists in the correct path.
- The document matches current repository reality.
- The document is useful for a new Codex or human contributor.
- Any verification performed is reported.

## 22. Quick Glossary

API layer:
FastAPI endpoints under `app/api/v1/endpoints/`.

Service layer:
Business use cases under `app/services/`.

Repository layer:
Persistence abstraction under `app/repositories/`.

Schema:
Pydantic request or response model under `app/schemas/`.

Model:
SQLAlchemy ORM entity under `app/models/`.

RBAC:
Role-Based Access Control, currently implemented with `USER` and `ADMIN`.

RAG:
Retrieval-Augmented Generation.

MCP:
Model Context Protocol.

LangGraph:
Graph-based orchestration framework planned for multi-agent workflows.

Qdrant:
Local vector database planned for semantic search and RAG.
