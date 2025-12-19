# Child: `alembic/versions/` — Migration Revisions Documentation

## WHY

This is the canonical history of DB schema changes.

## WHAT

Each migration file represents:
- the intent (“create tickets table”, “add incident table”, etc.)
- the forward change
- the rollback path

## HOW

Revisions are applied in order. Environments must not skip migrations.

## APPROACH

Rules:
- One migration per logical schema change
- Avoid manual edits after migrations are applied to shared environments
- Prefer clarity over cleverness (make migrations readable)

## ERROR → SOLUTION

- Enum type conflicts
  - Solution: treat enum changes as special migrations; validate carefully.
- Index/constraint missing
  - Solution: explicitly add it in migration and validate query performance.


