# Parent: `alembic/` — Database Migrations Documentation

## WHY

Schema changes must be controlled and versioned. Alembic provides:
- repeatable migrations
- consistent environments (dev/staging/prod)
- safe roll-forward / roll-back patterns

## WHAT

Children:
- `versions/` (child): each revision file is one schema change
Key files:
- `alembic/env.py`: migration runtime configuration (loads DB URL and model metadata)
- `script.py.mako`: template for generated migrations

## HOW (integration)

- Domain models live in `src/itsm_sdk/domain/`.
- Alembic loads SQLAlchemy metadata so it can generate diffs and apply migrations.
- DB connectivity and configuration come from environment variables (or a secret manager in cloud).

## APPROACH

Rules:
- One logical change per migration.
- Never rewrite old migrations once shared; create a new migration instead.
- Review migration diffs carefully (especially enum changes).

## STEPS (when changing schema)

1. Change domain models in `src/itsm_sdk/domain/`.
2. Generate a migration revision and review it.
3. Apply migrations locally and validate.
4. Add/update integration tests if needed.

## ERROR → SOLUTION

- Autogenerate shows no changes
  - Solution: ensure models are imported/visible to Alembic metadata.
- Migration fails in another environment
  - Solution: environment drift; apply migrations in order from a consistent baseline.


