# `src/itsm_sdk/udl/` — README

This folder is reserved for the **Unified Data Layer (UDL)**.

UDL is the SDK’s “single source of truth” store for knowledge ingested from:
- product docs
- PDFs/Word documents/images (OCR)
- SharePoint / Google Drive
- Jira / Teams / Slack

In a production SDK, this layer provides:
- unified schemas
- versioning and deduplication
- retention/archival rules
- reliable query interfaces for downstream AI retrieval

---

## Current status

This folder contains a **minimal working reference implementation**:
- `schema.py`: canonical UDL node contract
- `manager.py`: in-memory UDL manager (store/get/search/soft-delete + dedup by content hash)

This removes "placeholder-only" gaps while keeping the implementation simple enough for onboarding.

---

## Recommended sub-structure (when you implement UDL)

- `schema.py` (canonical schema definitions + versioning)
- `manager.py` (store/retrieve/update/delete + dedup/version logic)
- Suggested sub-areas (to be created when you implement persistence/indexing):
  - storage (Postgres tables, object storage, cache)
  - index (optional: vector indexes, text search indexes)

---

## How UDL connects to other layers

- ETL writes into UDL.
- AI retrieval workflows read from UDL (or a vector DB derived from UDL).
- Domain workflows can attach UDL knowledge to ticket decisions.

---

## Adding UDL code safely (step-by-step)

1. Define the schema contracts (what is a “node”, what is a “chunk”, what metadata is required?)
2. Implement persistence (PostgreSQL tables + indices)
3. Add migrations for schema changes (Alembic)
4. Implement idempotency + deduplication (hashing)
5. Add observability and operational runbooks

---

## Common errors and fixes

- **Schema mismatch**
  - Add a migration and bump schema version. Never mutate stored rows silently.

- **Duplicate content**
  - Ensure hashing is consistent (same normalization → same hash).


