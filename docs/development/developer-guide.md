# Developer Guide

## Setup

```bash
python3.12 -m venv venv
source venv/bin/activate
make install
cp .env.example .env
```

## Common Commands

```bash
make run
make format
make lint
make type-check
make test
make migrate
```

## Development Rules

- Keep API endpoints thin.
- Put business workflows in services.
- Put database queries in repositories.
- Add tests for new behavior.
- Run `ruff`, `mypy`, and `pytest` before finishing.
