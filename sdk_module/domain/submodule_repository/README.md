## domain / submodule_repository

### What belongs here

Repository patterns and CRUD access for domain entities:
- predictable create/get/update/delete semantics
- pagination patterns for listing
- boundaries where DB errors are wrapped into SDK errors

### Maps to real SDK code

- `src/itsm_sdk/domain/repository.py`

### How it connects to other modules

- Uses `src/itsm_sdk/infra/database.py` sessions.
- Depends on `src/itsm_sdk/domain/models.py` schema and Alembic migrations.
- Uses `src/itsm_sdk/foundation/exceptions.py` for error taxonomy and `src/itsm_sdk/foundation/logger.py` for observability.

### Key keywords / parameters

- id: stable record identity
- limit/offset: pagination controls

### Common errors and fixes

- “table not found”: migrations not applied or wrong DB configured.
- transaction issues: ensure session lifecycle and commit/rollback discipline are consistent.


