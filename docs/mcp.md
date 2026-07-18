# Model Context Protocol

The project includes a local MCP-style tool registry that can evolve toward an
official MCP server/client implementation.

## Files

```text
app/mcp/schemas.py
app/mcp/registry.py
app/mcp/server.py
app/api/v1/endpoints/mcp.py
```

## Current Tools

- `health`
- `time`

## API

List tools:

```text
GET /api/v1/mcp/tools
```

Call a tool:

```text
POST /api/v1/mcp/tools/call
```

Example body:

```json
{
  "name": "health",
  "arguments": {
    "source": "manual-test"
  }
}
```

## Production Follow-Ups

- official MCP protocol server
- official MCP client
- authentication for external tool calls
- enterprise system adapters
- tool execution auditing
