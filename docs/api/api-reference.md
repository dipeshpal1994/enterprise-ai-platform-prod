# API Reference

Base prefix:

```text
/api/v1
```

Interactive documentation:

```text
http://localhost:8000/docs
```

## Authentication

| Method | Path | Description |
| --- | --- | --- |
| POST | `/auth/register` | Register a user |
| POST | `/auth/login` | Login with JSON body |
| POST | `/auth/token` | OAuth2 password login for Swagger |
| POST | `/auth/refresh` | Refresh an access token |
| GET | `/auth/me` | Return the current user |

## Users

| Method | Path | Description |
| --- | --- | --- |
| GET | `/users/protected` | Admin-only authorization smoke test |

## Projects

| Method | Path | Description |
| --- | --- | --- |
| POST | `/projects` | Create an AI project |
| GET | `/projects` | List owned projects with search, status, and pagination |
| GET | `/projects/admin/all` | List all projects as an administrator |
| GET | `/projects/{project_id}` | Get an owned project |
| PUT | `/projects/{project_id}` | Update an owned project |
| DELETE | `/projects/{project_id}` | Delete a project as an administrator |

## Agents

| Method | Path | Description |
| --- | --- | --- |
| POST | `/agents` | Create an AI agent |
| GET | `/agents` | List project agents |
| GET | `/agents/{agent_id}` | Get an agent |
| PUT | `/agents/{agent_id}` | Update an agent |
| DELETE | `/agents/{agent_id}` | Delete an agent |
| POST | `/agents/{agent_id}/execute` | Execute an agent workflow |

## Documents

| Method | Path | Description |
| --- | --- | --- |
| POST | `/documents` | Ingest and index document content |
| GET | `/documents` | List project documents |
| GET | `/documents/{document_id}` | Retrieve a document |
| POST | `/documents/search` | Semantic document search |

## Jobs

| Method | Path | Description |
| --- | --- | --- |
| GET | `/jobs` | List background jobs for a project |
| GET | `/jobs/{job_id}` | Retrieve a background job |

## MCP

| Method | Path | Description |
| --- | --- | --- |
| GET | `/mcp/tools` | List local MCP tool definitions |
| POST | `/mcp/tools/call` | Invoke a local MCP tool |

## Observability

| Method | Path | Description |
| --- | --- | --- |
| GET | `/metrics` | Prometheus-compatible metrics |
| GET | `/health` | Application health |
