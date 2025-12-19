# Module: tests — Documentation

## Overview (concise)

The tests module defines how we validate SDK correctness:
- unit tests: fast, isolated, deterministic
- integration tests: real system wiring (database)

---

## Key test files (what they validate)

### Unit tests
WHAT THEY DO
- Validate configuration behavior, error taxonomy, workflow input validation, and ETL/UDL minimal contracts.

HOW THEY ORCHESTRATE
- They mock external boundaries (LLMs, DB sessions) and validate SDK behavior at module boundaries.

COMMON ERRORS / SOLUTIONS
- Flaky tests due to external reliance
  - Solution: remove external calls and use deterministic fixtures/mocks.

### Integration tests
WHAT THEY DO
- Validate PostgreSQL connectivity and repository CRUD behavior.

HOW THEY ORCHESTRATE
- Require DB environment configuration and migrations applied.

COMMON ERRORS / SOLUTIONS
- Connection refused / auth failure
  - Solution: validate DB status and credentials.
- Missing tables
  - Solution: apply migrations consistently before running tests.

---

## Orchestration with other modules

- Domain + Infra are the primary integration boundary for DB-backed tests.
- AI tests should avoid calling real providers; use mocks around the gateway.


