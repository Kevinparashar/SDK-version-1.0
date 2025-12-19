# `alembic/versions/` — README

This folder contains **Alembic revision files**. Each file represents one schema change.

---

## Rules for revision files

- **One logical change per revision**
  - Example: “create tickets table” is one revision.

- **Never edit old migrations after they have been applied**
  - Create a new revision instead.

- **Always review autogenerate output**
  - Autogenerate can miss indexes, constraints, or enum changes.

---

## Common issues

- **Migration applies locally but fails in another environment**
  - Different DB state. Fix by ensuring all environments apply migrations from a clean baseline.


