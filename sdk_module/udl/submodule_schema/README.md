## udl / submodule_schema

### What belongs here

The canonical schema/contracts for UDL nodes: how “knowledge objects” are represented consistently.

### Maps to real SDK code

- `src/itsm_sdk/udl/schema.py`

### How it connects to other modules

- ETL produces canonical documents that can be mapped into this schema.
- UDL manager enforces retrieval/search behavior based on this contract.

### Key keywords / parameters

- node_id: stable identifier
- node_type: classification (document/message/ticket/image/etc.)
- version: version tracking for updates
- deleted / deleted_at: soft-delete controls
- metadata: structured context

### Common errors and fixes

- Schema drift: treat schema changes as compatibility concerns; document and version them.


