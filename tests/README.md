# `tests/` — README

This folder contains automated tests for the SDK.

Testing is critical for an SDK because:
- many teams will depend on it
- breaking changes cost a lot
- integrations (DB/LLMs) fail in production in unpredictable ways

---

## Structure

- `unit/`
  - fast tests (no real DB, no real network)
  - use mocks for external calls

- `integration/`
  - tests that hit real dependencies (e.g., PostgreSQL)
  - may be skipped by default if env isn’t set up

---

## How to add a new test

1. Unit test first (mock external calls)
2. Add integration tests only when needed (DB, network)
3. Make failures actionable: assert error types and messages

---

## Common issues

- **Async tests failing**
  - Ensure `pytest-asyncio` installed and `pytest.ini` has `asyncio_mode = auto`.


