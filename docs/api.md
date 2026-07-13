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
