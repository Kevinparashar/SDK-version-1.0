# `src/itsm_sdk/foundation/` — README

The **Foundation layer** provides the SDK’s “always-on basics”:
- configuration
- logging
- error types
- the main SDK entry point (`ITSMSDK`)

This layer must stay **simple and dependency-light** because everything else builds on it.

---

## Files in this folder

- **`config.py`**
  - Central configuration object (`Config`) backed by env vars / `.env`.
  - Rule: config should be **serializable**, **typed**, and **validated**.

- **`logger.py`**
  - `ITSMLogger` wrapper for consistent SDK logging.
  - Rule: loggers should never crash the SDK; handle missing files, bad paths safely.

- **`exceptions.py`**
  - SDK-wide exception taxonomy (`ITSMSDKError`, `DatabaseError`, `AIError`, etc.).
  - Rule: raise domain-specific errors so SDK users can catch them predictably.

- **`sdk.py`**
  - `ITSMSDK` main class (initialization + lifecycle).
  - Rule: keep initialization explicit (`await sdk.initialize()`), and implement clean shutdown.

- **`__init__.py`**
  - Marks folder as a package.

---

## How this folder connects to others

- The infra layer uses `Config` for DB settings and `ITSMLogger` for observability.
- The AI layer uses `Config` for model settings and `ITSMLogger` for agent/workflow logs.
- The domain layer uses `exceptions.py` to report predictable failures.

---

## Adding a new foundation component (step-by-step)

1. Ask: “Is this truly foundational?”
   - If only used by one module, it probably belongs in that module.

2. Keep dependencies minimal
   - Prefer stdlib + `pydantic-settings` only.

3. Add tests
   - Unit test in `tests/unit/` for defaults, error cases, and config parsing.

4. Update docs
   - Add description here if it’s a new foundation primitive.

---

## Common errors and how to fix them

- **Pydantic settings import errors**
  - `Config` prefers `pydantic_settings.BaseSettings`. Ensure `pydantic-settings` is installed.

- **LOG_FILE path errors**
  - If logging to file, ensure the folder exists (e.g., `logs/`).


