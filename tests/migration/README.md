# Migration Verification

The migration verification process ensures that every migration can be
applied and rolled back safely.

## Manual Checklist

### Current Revision

```bash
alembic current
```

### History

```bash
alembic history
```

### Upgrade

```bash
alembic upgrade head
```

### Downgrade

```bash
alembic downgrade -1
```

### Upgrade Again

```bash
alembic upgrade head
```

Expected result:

- Migration succeeds.
- No SQLAlchemy errors.
- No missing tables.
- `alembic_version` reflects the latest revision.
