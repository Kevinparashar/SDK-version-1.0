# `src/itsm_sdk/` (SDK Package) — README

This folder contains the **actual installable Python package** for the ITSM SDK.
When someone runs `pip install -e .` (editable install) or installs a built wheel,
this is the package that gets imported: `import itsm_sdk`.

---

## What this folder is for

- Provide a **stable public API** for SDK users.
- Hide internal complexity behind a **small set of entry points**.
- Enforce a **layered architecture** (foundation → infra/domain → ai → higher layers).

---

## Files and what they mean

- **`__init__.py`**
  - Exposes the SDK “public surface” (e.g., `ITSMSDK`) and version metadata.
  - Rule: keep this file **minimal**—only exports, no heavy imports.

---

## Subfolders (layers)

- **`foundation/`**
  - Configuration, logging, exceptions, and the main SDK entry class.
- **`infra/`**
  - External integrations and infrastructure concerns (database connections, gateways, clients).
- **`domain/`**
  - ITSM domain models (Ticket/Incident/etc.) and domain repositories/services.
- **`ai/`**
  - Agent + workflows + gateway abstractions (LiteLLM, LangChain, Agno adapters).
- **`etl/`**
  - Reserved for ingestion/ETL pipelines (source connectors, parsers, loaders).
- **`udl/`**
  - Reserved for the Unified Data Layer (schemas, storage manager, versioning).

---

## How folders connect (data/control flow)

Typical call path:

1. **User code** imports `ITSMSDK` from `itsm_sdk`
2. `ITSMSDK.initialize()` creates foundational services (logger, config)
3. **AI calls** go through `ai/` but ultimately route via `ai/gateway.py` (LiteLLM)
4. **DB access** goes through `infra/database.py` and then `domain/repository.py`

Rule of thumb:
- `foundation/` should not depend on `ai/` or `domain/` (keep the base clean)
- `domain/` can depend on `infra/` (DB base types) and `foundation/` (logging/exceptions)
- `ai/` can depend on `foundation/` and `infra/` (for retrieval / DB access later)

---

## Adding a new file in this package (standard steps)

1. **Pick the correct layer**
   - If it’s configuration, logging, error types → `foundation/`
   - If it’s business concepts like “Ticket”, “Incident” → `domain/`
   - If it’s LLM agents/workflows → `ai/`
   - If it’s DB/network clients → `infra/`

2. **Create the file with:**
   - Clear docstring at top
   - Type hints
   - Small public surface (exported classes/functions)
   - Unit tests in `tests/unit/`

3. **Wire it cleanly**
   - Avoid circular imports (common SDK issue)
   - Prefer dependency injection (pass config/logger into constructors)

4. **Document it**
   - Update the local folder README (this file) if the file changes the architecture
   - Add usage example in `examples/` if it’s user-facing

---

## Common errors and fixes

- **ImportError / circular import**
  - Fix by moving heavy imports inside functions, or by introducing a small interface module.
  - Keep `__init__.py` minimal.

- **Module not found in VS Code**
  - Make sure interpreter is set to `venv` and run `pip install -e .`

- **Runtime fails after adding a file**
  - Ensure you created `__init__.py` in new folders.
  - Ensure dependencies are in `requirements.txt`.


