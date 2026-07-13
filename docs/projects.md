# AI Projects

## Overview

The AI Project module manages user-owned AI projects within the Enterprise AI Platform.

Each authenticated user can create and manage multiple projects.

Administrators can view and manage all projects.

---

## Features

- Create project
- Retrieve project
- Update project
- Delete project
- Pagination
- Search
- Status filtering
- Role-based authorization

---

## Project Lifecycle



Projects are owned by a single user.

---

## Ownership

Every project contains:

- id
- owner_id
- name
- description
- status
- created_at
- updated_at

Ownership is enforced by the service layer.

Users cannot access projects owned by other users.

Administrators have unrestricted access.

---

## Status Values

| Status | Description |
|---------|-------------|
| DRAFT | Newly created |
| ACTIVE | In use |
| ARCHIVED | No longer active |

---

## Security

Regular users

- Create own projects
- Read own projects
- Update own projects

Administrators

- Read all projects
- Delete any project
