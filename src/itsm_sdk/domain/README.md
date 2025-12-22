# `src/itsm_sdk/domain/` — README

This folder contains the **ITSM business domain**:
- data models (e.g., tickets)
- repositories (CRUD/data access patterns)

Rule: this folder should express **business meaning**, not infrastructure details.

---

## Files in this folder

- **`models.py`**
  - SQLAlchemy models representing ITSM entities (currently `Ticket`).
  - Contains enums like `TicketPriority` and `TicketCategory`.

- **`repository.py`**
  - Repository layer (currently `TicketRepository`) for CRUD operations.
  - Rule: repositories should be thin and predictable:
    - validate inputs
    - execute DB operations
    - translate low-level failures into `DatabaseError`

- **`__init__.py`**
  - Marks folder as a package.

---

## How this folder connects to others

- Depends on the infra database layer (see `src/itsm_sdk/infra/database.py`) for `Base` and sessions.
- Uses the foundation layer (see `src/itsm_sdk/foundation/logger.py` and `src/itsm_sdk/foundation/exceptions.py`) to provide consistent behavior.

Typical flow:
1. `infra.DatabaseManager` creates a session
2. `domain.TicketRepository` uses the session for CRUD
3. the AI layer can call domain services to enrich agent workflows

---

## Adding new domain entities (step-by-step)

1. Add a new model to `models.py` (or create `models_<name>.py` if it grows)
   - Include:
     - primary key
     - timestamps (`created_at`, `updated_at`)
     - meaningful constraints

2. Create a repository
   - Add CRUD methods and query helpers.

3. Migration
   - Create an Alembic revision:
     - `alembic revision -m "add <entity>" --autogenerate`
   - Apply migration:
     - `alembic upgrade head`

4. Tests
   - Unit test repository logic (mock session)
   - Integration test against a dev DB (mark as skipped if DB not configured in CI)

---

## Common errors and fixes

- **Enum mismatch errors**
  - If you change enum values, create a migration and update DB types carefully.

- **Missing table errors**
  - Run migrations: `alembic upgrade head`.

- **Async SQLAlchemy errors**
  - Ensure you’re using `AsyncSession` and `postgresql+asyncpg://` URLs.


