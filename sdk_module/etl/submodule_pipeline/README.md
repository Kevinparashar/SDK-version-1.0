## etl / submodule_pipeline

### What belongs here

Normalization logic that converts raw records (from many sources) into a canonical document contract suitable for UDL storage.

### Maps to real SDK code

- `src/itsm_sdk/etl/pipeline.py`

### How it connects to other modules

- ETL output becomes UDL nodes.
- AI can later consume UDL content for retrieval-grounded answers.

### Key keywords / parameters

- source / source_id: traceability back to origin system
- title / content: canonical text fields
- metadata: preserves source-specific context safely

### Common errors and fixes

- Empty content: fix extraction upstream (decoding/OCR/parsing).
- Missing identifiers: enforce source/source_id presence for dedup and audit.


