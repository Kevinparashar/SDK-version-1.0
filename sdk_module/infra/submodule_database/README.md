## infra / submodule_database

### What belongs here

Database connectivity and session management for PostgreSQL:
- engine/session creation
- connection pooling and lifecycle
- environment-driven connection configuration

### Maps to real SDK code

- `src/itsm_sdk/infra/database.py`

### How it connects to other modules

- Domain repositories require database sessions from infra.
- Alembic migrations define the schema that repositories depend on.

### Key keywords / parameters

- DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD
- Connection pooling concepts: pool_size, max_overflow (production tuning)

### Common errors and fixes

- Connection refused/auth failure: validate DB service and credentials.
- Missing schema/tables: apply migrations before running repositories.


