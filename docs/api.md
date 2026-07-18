# REST API

Base URL

```
/api/v1
```

---

# Create Project

```
POST /projects
```

Authorization

Bearer Token

Request

```json
{
  "name": "Enterprise AI",
  "description": "AI Platform"
}
```

Response

```json
{
  "id": 1,
  "name": "Enterprise AI",
  "status": "DRAFT"
}
```

---

# List Projects

```
GET /projects
```

Query Parameters

| Name | Description |
|------|-------------|
| page | Page number |
| page_size | Page size |
| search | Search by name |
| status | Filter by status |

Example

```
GET /projects?page=1&page_size=20&search=AI
```

---

# Get Project

```
GET /projects/{id}
```

---

# Update Project

```
PUT /projects/{id}
```

---

# Delete Project

```
DELETE /projects/{id}
```

Administrator only.

---

# List All Projects

```
GET /projects/admin/all
```

Administrator only.

---

# Create Agent

```
POST /agents
```

Authorization

Bearer Token

Request

```json
{
  "project_id": 1,
  "name": "Research Assistant",
  "description": "Answers enterprise questions.",
  "agent_type": "ASSISTANT",
  "system_prompt": "You are a helpful assistant.",
  "configuration": {
    "temperature": 0.2
  }
}
```

---

# List Agents

```
GET /agents?project_id=1
```

---

# Get Agent

```
GET /agents/{agent_id}
```

---

# Update Agent

```
PUT /agents/{agent_id}
```

---

# Delete Agent

```
DELETE /agents/{agent_id}
```

---

# Execute Agent

```
POST /agents/{agent_id}/execute
```

Only agents with `ACTIVE` status can be executed.

---

# Ingest Document

```
POST /documents
```

---

# List Documents

```
GET /documents?project_id=1
```

---

# Search Documents

```
POST /documents/search
```

---

# List Background Jobs

```
GET /jobs?project_id=1
```

---

# Get Background Job

```
GET /jobs/{job_id}
```
