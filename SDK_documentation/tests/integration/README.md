# Child: `tests/integration/` — Integration Tests Documentation

## WHY

Integration tests validate that multiple modules work together correctly, especially around:
- database connectivity
- migrations
- repository CRUD behavior

## WHAT

Typical contents:
- DB connection lifecycle validation
- repository operations against a real DB
- migration sanity checks (optional)

## HOW

Integration tests require:
- a reachable PostgreSQL instance
- correct DB configuration in environment variables
- migrations applied so tables exist

## APPROACH

Rules:
- Keep integration tests focused (don’t test everything in one test).
- Use dedicated test databases if possible.
- Ensure cleanup strategy exists (so tests don’t leave state behind).

## STEPS

1. Ensure DB is running and credentials are correct.
2. Apply migrations before running tests.
3. Run integration tests after unit tests pass.

## ERROR → SOLUTION

- Connection refused / auth failures
  - Solution: verify Postgres status and credentials.
- Table missing
  - Solution: apply migrations.
- Tests are flaky due to shared DB state
  - Solution: isolate DB per test run or reset state reliably.


