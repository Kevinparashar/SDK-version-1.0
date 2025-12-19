# Child: `tests/unit/` — Unit Tests Documentation

## WHY

Unit tests provide fast confidence for:
- business logic
- prompt rendering and workflow validation
- error handling behavior
- configuration parsing defaults

## WHAT

Typical contents:
- tests for foundation config/logging and lifecycle behavior
- tests for AI workflow input validation (mock gateway calls)
- tests for domain repository logic (mock sessions)

## HOW

Unit tests:
- should not require a running database
- should not call real LLM endpoints
- should run quickly and deterministically

## APPROACH

- Prefer mocking external boundaries (LLM calls, DB sessions).
- Validate error types and messages to improve debugging for SDK users.

## STEPS

1. Create a test file that matches the module under test.
2. Add tests for:
   - expected success behavior
   - invalid inputs
   - exception conversion and logging behavior

## ERROR → SOLUTION

- Tests failing due to missing dependencies
  - Solution: ensure dependencies are installed and environment is clean.
- Tests failing due to wrong interpreter in IDE
  - Solution: set interpreter to project venv and re-run tests.


