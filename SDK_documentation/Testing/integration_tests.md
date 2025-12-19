# Integration Tests — SDK Version 1.0

## WHY

Integration tests validate real system wiring. For this SDK, the most important integration is PostgreSQL:
- database connectivity works
- migrations create the expected schema
- repositories function correctly against the real DB

## WHAT

Integration tests should cover:
- DB lifecycle (connect, session, close)
- CRUD paths for core domain entities
- migration sanity (tables exist and match the current schema expectations)

## STEPS

1. Ensure PostgreSQL is running and reachable.
2. Ensure environment configuration points to the right database.
3. Apply migrations so schema exists.
4. Run integration tests and confirm they pass.

## ERROR HANDLING

Common integration failures:
- connectivity (DB not running, wrong host/port, auth failures)
- schema missing (migrations not applied)
- schema drift (DB is older/newer than expected)

## SOLUTIONS

- Validate credentials and network reachability
- Apply migrations in order and avoid manual DB changes
- Use dedicated test DBs or reset state between runs


