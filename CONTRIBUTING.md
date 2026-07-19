# Contributing

## Development Workflow

1. Create a focused branch from `master`.
2. Install dependencies with `pip install -e ".[dev,all]"`.
3. Make the smallest coherent change that satisfies the task.
4. Run the full verification suite before committing.
5. Update documentation when behavior, APIs, configuration, or operations change.

## Required Checks

```bash
venv/bin/ruff format .
venv/bin/ruff check .
venv/bin/mypy app
venv/bin/pytest -v
```

## Engineering Standards

- Keep API endpoints thin.
- Put business logic in services.
- Keep SQLAlchemy access inside repositories.
- Use typed exceptions instead of raw `ValueError` for domain failures.
- Keep secrets out of Git.
- Preserve deterministic local fallbacks for optional providers.
- Prefer clear, typed code over premature abstraction.

## Commit Style

Use conventional commits where practical:

```text
feat(projects): add project archive workflow
fix(auth): reject inactive users during login
docs(runbook): update local verification commands
```
