# AI Agents

## Overview

The AI Agent module manages project-scoped agents that will later connect to
LangChain, LangGraph, MCP tools, and RAG pipelines.

Current implementation provides the domain foundation, CRUD APIs, and a
lightweight execution path that reserves the future orchestration boundary.

## Capabilities

- Create agents inside owned AI projects
- List agents by project
- Retrieve agent details
- Update agent metadata and lifecycle status
- Delete agents
- Execute active agents through the supervisor abstraction
- Enforce project ownership
- Prevent duplicate agent names inside a project

## API

Base path:

```text
/api/v1/agents
```

Endpoints:

```text
POST   /agents
GET    /agents?project_id={project_id}
GET    /agents/{agent_id}
PUT    /agents/{agent_id}
DELETE /agents/{agent_id}
POST   /agents/{agent_id}/execute
```

All endpoints require bearer token authentication.

## Lifecycle

Agent status values:

| Status | Description |
|--------|-------------|
| DRAFT | Agent is being configured |
| ACTIVE | Agent can be executed |
| DISABLED | Agent is temporarily unavailable |
| ARCHIVED | Agent is retained but not active |

Only `ACTIVE` agents can be executed.

## Agent Types

| Type | Purpose |
|------|---------|
| ASSISTANT | General assistant workflow |
| RAG | Retrieval-augmented workflow |
| SQL | Database question-answering workflow |
| TOOL | Enterprise tool-calling workflow |
| SUPERVISOR | Multi-agent orchestration workflow |

## Architecture

```text
FastAPI endpoint
  |
  v
AgentService
  |
  +--> AgentRepository
  |
  +--> ProjectRepository
  |
  v
AgentSupervisor
  |
  v
AgentWorkflowRunner
```

The current `AgentWorkflowRunner` is intentionally lightweight. It gives the
platform a stable execution boundary before LangGraph and LangChain are added.

## Ownership

Agents belong to projects. Projects belong to users.

Authorization flow:

```text
JWT
  |
  v
Current User
  |
  v
AgentService
  |
  v
Project ownership check
  |
  v
Agent operation
```

Users cannot access agents attached to projects they do not own.

