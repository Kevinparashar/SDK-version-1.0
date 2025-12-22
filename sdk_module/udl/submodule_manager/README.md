## udl / submodule_manager

### What belongs here

UDL storage/retrieval behaviors:
- upsert/store semantics
- retrieval by id
- search behaviors (text match, filtering)
- deduplication and versioning
- soft-delete behavior

### Maps to real SDK code

- `src/itsm_sdk/udl/manager.py`

### How it connects to other modules

- Receives normalized documents from ETL and stores them as UDL nodes.
- Serves as the foundation for future retrieval grounding in AI workflows.

### Key keywords / parameters

- include_deleted: admin/debug visibility control
- content hash: deduplication key
- limit: search result bound

### Common errors and fixes

- Missing node: confirm it wasn’t soft-deleted; use include_deleted for admin views.
- Unexpected version increments: understand dedup rules (same content hash implies “same content”).


