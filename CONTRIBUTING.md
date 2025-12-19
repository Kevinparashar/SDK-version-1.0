# Contributing Guide — ITSM SDK (Internal)

This project is intended for **internal use**. Contributions must follow internal engineering standards.

## WHY

An SDK is consumed by multiple teams. Small mistakes become widespread incidents. This guide enforces:
- predictable code quality
- stable public APIs
- documentation accuracy
- safe database/schema evolution

## WHAT

This guide covers:
- branching and PR expectations
- coding standards
- documentation requirements
- testing requirements
- release/versioning discipline

## HOW

### 1) Contribution workflow

- Create a feature branch with a clear name.
- Make focused commits.
- Open a PR with:
  - purpose
  - scope
  - risk assessment
  - test evidence
  - documentation updates

### 2) Code standards (non-negotiable)

- Keep the layered architecture intact:
  - `foundation` must not import higher layers
  - avoid circular dependencies
- Use type hints for public functions and core classes.
- Use the SDK exception taxonomy for predictable error handling.
- Do not log secrets.

### 3) Documentation standards

- Root `README.md` is code-free and conceptual.
- Folder `README.md` must be updated if you change architecture or add new files.
- `SDK_documentation/` must be updated if you change onboarding flows.
- Ops playbook (`docs/OPERATIONS_TROUBLESHOOTING.md`) must be updated if you introduce new failure modes.

### 4) Testing standards

- Unit tests required for new features.
- Integration tests required for DB schema/data changes (or explicitly documented why not).
- Tests must validate error types and failure modes (not just happy paths).

### 5) Database and migrations

- Any schema change requires an Alembic migration.
- Never edit applied migrations; create new ones.
- Validate migration behavior in a clean environment.

## COMMON ERRORS / SOLUTIONS

- “Works on my machine” changes
  - Solution: recreate environment, tighten dependency versions, add tests and docs.
- Breaking changes to public API
  - Solution: bump major version and provide migration notes in `CHANGELOG.md`.


