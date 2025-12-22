# Unit Tests — SDK Version 1.0

## WHY

Unit tests protect the SDK’s core logic and prevent regressions without requiring external systems.

## WHAT

Unit tests should cover:
- configuration parsing and defaults
- error taxonomy and exception conversion
- workflow manager input validation
- agent behavior control logic (without calling real LLMs)
- repository behavior using mocked DB sessions

## STEPS

1. Add unit tests whenever you add or change behavior in `src/itsm_sdk/`.
2. Mock external boundaries:
   - AI gateway calls
   - DB sessions
   - external service clients
3. Validate both:
   - success behavior
   - failure behavior (error type + message)

## ERROR HANDLING

Common unit test failures:
- wrong assumptions about defaults
- missing required input variables for workflows
- uncaught exceptions not converted to SDK error types

## SOLUTIONS

- Make error messages actionable (what input was missing, what config key is invalid)
- Reduce side effects and top-level imports to avoid flaky import-time failures


