# AI Agents

AI agents are project-scoped runtime configurations that execute through the
agent supervisor and workflow boundary.

## Phase Coverage

- Phase 5 introduced the agent domain, CRUD API, supervisor, workflow runner,
  graph runner, and execution endpoint.
- Phase 4 added prompt/chain/LLM adapter boundaries used by agent workflows.
- Phase 6 allows future agent tool use through the MCP registry.

## Capabilities

- Create project-scoped agents.
- List agents by project.
- Retrieve agent details.
- Update metadata, type, status, prompt, and configuration.
- Delete agents.
- Execute active agents.
- Enforce project ownership.
- Reject duplicate agent names within a project.

## Data Model

Model:

```text
app/models/ai_agent.py
```

Agent types:

- `ASSISTANT`
- `RAG`
- `SQL`
- `TOOL`
- `SUPERVISOR`

Agent statuses:

- `DRAFT`
- `ACTIVE`
- `DISABLED`
- `ARCHIVED`

Only active agents can execute.

## Execution Flow

```text
POST /api/v1/agents/{agent_id}/execute
  |
AgentService
  |
Project ownership validation
  |
AgentSupervisor
  |
AgentWorkflowRunner
  |
AgentWorkflowResult
```

## Implementation Files

```text
app/api/v1/endpoints/agents.py
app/services/agent_service.py
app/repositories/agent_repository.py
app/agents/supervisor.py
app/agents/workflows.py
app/agents/graph.py
app/agents/chains.py
app/agents/llm.py
app/schemas/agent.py
```

## Tests

```text
tests/api/test_agents.py
tests/services/test_agent_service.py
tests/repositories/test_agent_repository.py
tests/unit/test_platform_integrations.py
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
