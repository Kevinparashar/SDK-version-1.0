# Module: alembic — Documentation

## Overview (concise)

The alembic module documents database migration discipline for the SDK.
Migrations ensure schema changes are repeatable and consistent across environments.

---

## Key files and what they do

### Migration configuration
WHAT IT DOES
- Defines how migrations locate the database and model metadata.

IMPORTANT KEYWORDS / PARAMETERS
- revision: unique migration ID
- down_revision: parent revision
- upgrade/downgrade: forward/backward schema changes

HOW IT INTERACTS
- Domain model changes require migrations.
- DB operations in repositories assume schema exists and is current.

COMMON ERRORS / SOLUTIONS
- Autogenerate shows no changes
  - Solution: ensure models are visible to the metadata used by migrations.
- Migration fails in another environment
  - Solution: environment drift; apply migrations in order from a consistent baseline.

---

## Orchestration with other modules

- Domain: schema originates from domain models.
- Infra: runtime DB connections rely on the migrated schema.


