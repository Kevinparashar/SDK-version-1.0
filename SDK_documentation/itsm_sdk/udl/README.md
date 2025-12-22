# Child: `src/itsm_sdk/udl/` — UDL Layer Documentation (Scaffold)

## WHY

UDL (Unified Data Layer) is the “single source of truth” store for knowledge ingested from:
- documents (PDF/Word/product docs)
- enterprise platforms (SharePoint/Drive/Jira/Teams/Slack)
- images (OCR)

It enables:
- unified search and retrieval
- versioning and deduplication
- consistent downstream AI consumption

## WHAT

This layer is currently documented scaffolding; it can be implemented incrementally.

## HOW (integration)

- ETL writes normalized content into UDL.
- AI workflows read from UDL (or derived indexes) for grounded answers.

## APPROACH

Production-grade UDL typically includes:
- schema versioning and migration strategy
- deduplication (hashing)
- retention/archival rules
- access control/multi-tenancy boundaries
- operational visibility (metrics/logs)

## STEPS (starting UDL implementation)

1. Define schema contracts and versioning rules.
2. Implement persistence in PostgreSQL (tables + indexes).
3. Add migrations and apply them consistently.
4. Add query interfaces for AI retrieval use cases.

## ERROR → SOLUTION

- schema drift: add migrations; never silently mutate stored rows
- duplicates: align normalization + hashing strategy


