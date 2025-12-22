# sdk_module — SDK Module Documentation (Company-Style)

This `sdk_module/` folder is a **distribution-ready documentation package** for the SDK.

It is structured to look and read like standard product documentation:
- clear module boundaries
- consistent WHY / WHAT / HOW / KEYWORDS / ERRORS / SOLUTIONS sections
- a visual diagram of the module structure
- a versioned update process so docs stay aligned with code

## What is inside

- `images/`
  - Visual diagrams of module structure and relationships.
- One folder per SDK module:
  - `foundation/`, `infra/`, `domain/`, `ai/`, `etl/`, `udl/`, `tests/`, `alembic/`, `examples/`
  - Each module folder contains:
    - component subfolders (for mental grouping)
    - `docs/README.md` (the module’s documentation entry point)
    - `sdk_module/<module>/py/` (a snapshot copy of the real SDK’s Python files for analysis inside `sdk_module/`)
- `VERSION`
  - Documentation package version (align with SDK versioning strategy).
- `CHANGELOG.md`
  - Documentation change history.
- `DOC_UPDATE_SYSTEM.md`
  - The process that keeps docs in sync with SDK changes.
 - `generate_line_by_line_docs.py`
   - Generates line-by-line explanations for every `.py` file under `sdk_module/*/py/`.
 - `sdk_module/<module>/docs/py_line_by_line/` (inside each module folder)
   - Generated markdown: one file per `.py`, explaining each line (stored with the same module name).

## How to use this documentation

1. Start with `images/folder_structure.svg` to understand the layout.
2. Read modules in recommended order:
   - `foundation` → `infra` → `domain` → `ai` → `etl` → `udl`
3. Then review operational modules:
   - `tests`, `alembic`, `examples`

## Scope note

This documentation describes the **actual SDK code** living outside this folder (in the repository’s Python package).
The documentation here explains:
- what the code does
- how modules orchestrate
- what parameters matter
- and how to troubleshoot failures

## Source snapshot note (why the snapshot folders exist here)

The original SDK Python code lives in `src/itsm_sdk/` (src/ layout), plus supporting folders like `tests/`, `examples/`, and `alembic/`.

To satisfy “analyze SDK code inside `sdk_module/`”, this folder includes a **read-only snapshot** under:
- `sdk_module/<module>/py/`

These files are copies of the real SDK code and should be refreshed whenever the SDK changes.

