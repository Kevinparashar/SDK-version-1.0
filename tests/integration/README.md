# `tests/integration/` — README

Integration tests validate components working together against real dependencies (like PostgreSQL).

---

## What belongs here

- Database connection and session lifecycle
- Real CRUD against a dev DB
- Alembic migration sanity checks (optional)

---

## Running integration tests

Make sure you have DB env vars set (or a `.env`):
- `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`

Then run:
- `pytest tests/integration -v`

---

## Common issues

- **DB not running / connection refused**
  - Start Postgres and verify with `psql`.


