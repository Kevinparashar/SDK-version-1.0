# Parent: `tests/` — Testing Documentation

## WHY

An SDK is used by multiple developers and teams; testing ensures:
- changes don’t break users
- behavior is stable across versions
- failures are caught early (before production)

## WHAT

Children:
- `unit/` (child): fast tests, no real external dependencies
- `integration/` (child): tests that touch real systems (e.g., PostgreSQL)

## HOW (integration)

- Unit tests validate folder-level logic in `src/itsm_sdk/` without real network/DB.
- Integration tests validate cross-component wiring (DB manager + repository + models).

## APPROACH

Rules:
- Unit tests are mandatory for new features.
- Integration tests are recommended for DB/messaging/API changes.
- Tests should validate error types, not just happy paths.
- Avoid live external APIs for tests unless you have dedicated test environments.

## STEPS (adding a new test)

1. Add a unit test first (mock external calls).
2. Add integration test only if it validates real wiring.
3. Ensure test names describe the behavior and failure reason clearly.

## ERROR → SOLUTION (common)

- Async test failures
  - Solution: ensure async test support is enabled and consistent.
- Integration tests failing in CI
  - Solution: mark them as optional or provide CI DB services.
- Flaky tests
  - Solution: remove external dependency reliance, use deterministic fixtures.


