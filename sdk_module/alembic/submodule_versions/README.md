## alembic / submodule_versions

### What belongs here

Migration revisions: the ordered history of schema changes.

### Maps to real SDK code

- `alembic/versions/*.py` (repository root migration scripts)

### How it connects to other modules

- Domain model changes require new migrations.
- Infra + repositories assume migrations have been applied.

### Key keywords / parameters

- revision / down_revision: migration chain identity
- upgrade / downgrade: forward/backward schema steps

### Common errors and fixes

- Migration ordering conflicts: resolve revision chain and avoid manual edits that break ancestry.


