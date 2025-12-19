# Changelog — ITSM SDK

This file tracks **user-facing** changes to the SDK.

## WHY

SDK consumers must be able to understand:
- what changed
- whether it is breaking
- what they need to do to upgrade

## HOW TO USE THIS FILE

- Keep entries concise.
- Always mention breaking changes clearly.
- Link to internal tickets/PRs where applicable.

---

## 1.0.0 (2025-12-19)

### Added
- Layered SDK package structure (`foundation`, `infra`, `domain`, `ai`, `etl`, `udl`)
- Central documentation system:
  - code-free root `README.md`
  - folder-level READMEs
  - category-based `SDK_documentation/`
  - operations playbook in `docs/OPERATIONS_TROUBLESHOOTING.md`
- PostgreSQL migrations via Alembic baseline
- Minimal AI gateway + templated workflow manager + ITSM agent baseline

### Changed
- Standardized Python baseline to 3.10+
- Standardized licensing metadata as Proprietary (internal)

### Known limitations
- Agno adapter is version-agnostic and requires pinning/validation in your environment for full feature parity.
- ETL and UDL are minimal reference implementations intended for incremental hardening.


