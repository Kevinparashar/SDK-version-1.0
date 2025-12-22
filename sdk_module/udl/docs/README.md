# Module: udl — Documentation

## Overview (concise)

UDL (Unified Data Layer) is the canonical store for normalized content and knowledge.
It provides consistent semantics for retrieval, versioning, and soft-delete behaviors.

---

## Key `.py` files and what they do

### `src/itsm_sdk/udl/schema.py`
WHAT IT DOES
- Defines the canonical UDL node contract and node types.

IMPORTANT KEYWORDS / PARAMETERS
- node_id: unique identifier for retrieval
- node_type: document/message/ticket/image classification
- version: version counter for updates
- deleted/deleted_at: soft-delete control
- metadata: structured context attached to content

HOW IT INTERACTS
- ETL output is mapped into UDL nodes.
- AI retrieval can later read from UDL nodes.

### `src/itsm_sdk/udl/manager.py`
WHAT IT DOES
- Minimal in-memory UDL manager:
  - store (upsert)
  - retrieve
  - search
  - soft-delete
  - deduplicate by content hash

IMPORTANT KEYWORDS / PARAMETERS
- include_deleted: controls visibility of deleted nodes
- content hash: used for deduplication and versioning semantics
- limit: search result bound

COMMON ERRORS / SOLUTIONS
- Error: “missing node”
  - Solution: check if node was soft-deleted; use include_deleted in admin/debug contexts.
- Error: unexpected “duplicate update”
  - Solution: understand dedup behavior: identical content hashes map to the same node and increment version.

---

## Orchestration with other modules

- ETL: produces canonical documents that become UDL nodes.
- AI: can later integrate retrieval grounding from UDL.
- Infra: future persistent UDL storage will use PostgreSQL and migrations.


