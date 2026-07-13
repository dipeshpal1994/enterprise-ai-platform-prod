# Project Module Architecture

```
FastAPI Endpoint
        │
        ▼
ProjectService
        │
        ▼
ProjectRepository
        │
        ▼
PostgreSQL
```

---

## Layers

### API Layer

Responsibilities

- Request validation
- Authentication
- HTTP responses

---

### Service Layer

Responsibilities

- Ownership validation
- Business rules
- Pagination
- Filtering

---

### Repository Layer

Responsibilities

- SQLAlchemy queries
- Persistence
- Transactions

---

## Authorization

```
JWT

↓

Current User

↓

Role Validation

↓

Project Ownership

↓

Repository
```

---

## Search

Search uses

```
ILIKE
```

to perform case-insensitive matching.

---

## Pagination

Offset

```
(page - 1) * page_size
```

Limit

```
page_size
```
