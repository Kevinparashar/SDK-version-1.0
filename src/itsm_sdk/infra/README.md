# `src/itsm_sdk/infra/` — README

This folder contains **infrastructure code**: database connections and (later) HTTP clients,
service adapters, queues, caches, etc.

Infrastructure code is about **how** you connect to systems (PostgreSQL, HTTP, Kafka),
not **what** the business means (that belongs in the domain layer).

---

## Files in this folder

- **`database.py`**
  - `DatabaseManager` manages:
    - creating the SQLAlchemy async engine
    - session factory (`AsyncSession`)
    - lifecycle (`initialize()` / `close()`)
  - Uses `Config.get_database_url()` to build the URL.

- **`__init__.py`**
  - Marks folder as a package.

---

## How this folder connects to others

- The domain layer imports `Base` from `src/itsm_sdk/infra/database.py` for SQLAlchemy models.
- The domain repositories expect an `AsyncSession` created from `DatabaseManager`.
- `src/itsm_sdk/foundation/config.py` provides DB credentials.

---

## Adding a new infrastructure integration (recommended approach)

1. Create a dedicated module
   - Example modules (names only): http client, redis client, Jira client

2. Keep credentials/config in the foundation config (`src/itsm_sdk/foundation/config.py`)
   - Never hardcode secrets
   - Prefer environment variables + `.env`

3. Provide a small, testable interface
   - Example: `JiraClient.search_issues(jql: str) -> list[Issue]`

4. Add observability
   - Log key operations + errors
   - Add retry/backoff (use `tenacity` if needed)

---

## Common errors and fixes

- **`asyncpg` / DB driver errors**
  - Ensure `asyncpg` is installed and your DB URL starts with `postgresql+asyncpg://`.

- **Connection refused**
  - PostgreSQL not running, wrong host/port, wrong credentials.
  - Test with `psql -U <user> -d <db>`.

- **Too many connections**
  - Tune pool sizes in `DatabaseManager` and/or Postgres max connections.


