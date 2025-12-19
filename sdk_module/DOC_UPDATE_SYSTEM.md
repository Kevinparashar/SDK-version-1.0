# Documentation Update System (Version Control for Docs)

## WHY

SDK documentation becomes unreliable when it drifts from code.
This system ensures the `sdk_module/` docs remain accurate as the SDK evolves.

## WHAT

This documentation package is updated using:
- `sdk_module/VERSION` (documentation version)
- `sdk_module/CHANGELOG.md` (what changed in docs)
- module `docs/README.md` files (module-level truth)

## HOW (Rules)

### Rule 1 — Every code change must update docs

If you change SDK code in a module, you must update:
- that module’s `sdk_module/<module>/docs/README.md`
- and `sdk_module/CHANGELOG.md` if the change is user-facing

### Rule 2 — Versioning

- Patch updates: typos, clarifications, non-behavior changes
- Minor updates: new feature docs, new modules/files, new parameters
- Major updates: breaking changes, architecture rewrites, renamed public interfaces

Update `sdk_module/VERSION` accordingly.

### Rule 3 — Review gate

Every PR must include a documentation review checklist:
- does it describe WHY/WHAT/HOW?
- does it name key keywords/parameters?
- does it list common errors and fixes?
- does it describe orchestration with other modules?

## STEPS (When adding a new file to the SDK)

1. Add the new file to the SDK codebase.
2. Update the relevant module doc (`sdk_module/<module>/docs/README.md`):
   - purpose of file
   - important classes/functions
   - key parameters
   - error cases
3. If the change affects other modules, update their docs too.
4. Update `sdk_module/CHANGELOG.md`.
5. Bump `sdk_module/VERSION` if needed.

## STEPS (When SDK code changes and you want refreshed line-by-line docs)

1. Ensure the SDK code is up to date under `src/itsm_sdk/` (src/ layout).
2. Run `sdk_module/refresh_py_snapshots.sh` to:
   - refresh `sdk_module/<module>/py/` snapshots
   - regenerate `sdk_module/<module>/docs/py_line_by_line/` explanations


