# Parent: `src/itsm_sdk/` — SDK Package Documentation

## WHY

`src/itsm_sdk/` is the **installable Python package folder** for this repository (src-layout). This is where all SDK runtime code lives and where developers import from (`import itsm_sdk`).

## WHAT

Children (subfolders) and their roles:
- `foundation/`: configuration, logging, error taxonomy, lifecycle entry point
- `infra/`: database (and future messaging/network clients)
- `domain/`: ITSM business models and repositories
- `ai/`: AI gateway, workflows, agent behaviors, optional agent-framework adapters
- `etl/`: ETL/ingestion scaffolding (documented, extendable)
- `udl/`: UDL scaffolding (documented, extendable)

## HOW (integration)

Typical dependency direction:
- `foundation` is the base; everyone uses it.
- `infra` uses `foundation` config/logging and exposes DB sessions/clients.
- `domain` uses `infra` for DB base/session patterns and expresses ITSM meaning.
- `ai` uses `foundation` for config/logging and routes LLM calls through a gateway; it can optionally use `domain` context.
- `etl` and `udl` are planned layers; they feed knowledge into AI retrieval and workflows.

## APPROACH

SDK design principles used here:
- Layer separation and minimal coupling
- Stable public API surface (small and predictable entry points)
- Dependency injection (pass config/logger/clients instead of global imports)
- Consistent error taxonomy (raise SDK-specific exceptions)
- Documentation-first for new joiners

## STEPS (adding a new file)

1. Decide the correct layer (foundation/infra/domain/ai/etl/udl).
2. Define a small public interface and keep internals private.
3. Add tests in `tests/unit` first; add integration tests only if needed.
4. Update the relevant folder documentation under `SDK_documentation/`.

## ERROR → SOLUTION (common)

- Import/circular dependency errors
  - Solution: reduce top-level imports, split interfaces, enforce layer direction.
- Dependency/version mismatch
  - Solution: re-create venv, re-install dependencies, pin versions after stabilization.
- Confusing structure for new joiners
  - Solution: update folder docs with the WHY/WHAT/HOW and add a flow diagram if needed.


