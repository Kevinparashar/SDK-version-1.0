## tests / submodule_integration

### What belongs here

Integration tests that validate real wiring between modules and external dependencies (primarily PostgreSQL):
- DB connectivity
- migrations applied
- repository CRUD behaviors

### How it connects to other modules

- Validates infra + domain behavior together.
- Depends on alembic migrations and correct environment config.

### Common errors and fixes

- Connection refused/auth failure: validate DB service, credentials, network access.
- Missing tables: apply migrations before running integration tests.


