# `alembic/` — README

This folder contains **database migrations** managed by Alembic.

---

## Why Alembic exists in an SDK

If your SDK includes persistent storage (PostgreSQL), then schema changes are inevitable.
Alembic provides a controlled, versioned way to:
- create tables
- evolve columns/types
- keep environments consistent (dev/staging/prod)

---

## What’s inside

- `env.py`
  - Alembic runtime configuration.
  - Resolves DB URL from environment variables.
  - Loads SQLAlchemy metadata (`Base.metadata`) so `--autogenerate` can work.

- `versions/`
  - Revision files (each file is one schema change).

- `script.py.mako`
  - Template used when generating new migration files.

---

## How to run migrations

1. Set your DB env vars (or `.env`):
   - `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`

2. Run:
   - `alembic upgrade head`

---

## How to create a new migration

- Make model changes in `src/itsm_sdk/domain/models.py`
- Then run:
  - `alembic revision -m "describe change" --autogenerate`
- Review the generated diff carefully (don’t blindly trust autogenerate)
- Apply:
  - `alembic upgrade head`

---

## Common issues

- **Autogenerate shows no changes**
  - Ensure models are imported in `alembic/env.py`.


