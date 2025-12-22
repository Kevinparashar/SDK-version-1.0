# Module: etl — Documentation

## Overview (concise)

The ETL module defines how raw records from various sources are normalized into a canonical document contract.
This enables consistent downstream storage (UDL) and later indexing/retrieval.

---

## Key `.py` files and what they do

### `src/itsm_sdk/etl/pipeline.py`
WHAT IT DOES
- Normalizes raw records into canonical ETL documents.
- Enforces minimum validation rules (required identifiers and non-empty content).

IMPORTANT KEYWORDS / PARAMETERS
- source: origin system name (SharePoint/Jira/etc.)
- source_id: identifier in the origin system
- title/content: canonical fields used for search and reasoning
- metadata: preserves source-specific context without breaking canonical schema

HOW IT INTERACTS
- ETL output feeds into UDL storage.
- UDL can deduplicate and version content over time.

COMMON ERRORS / SOLUTIONS
- Error: empty or missing content
  - Solution: fix extraction step upstream; ensure decoded text exists before normalization.
- Error: missing identifiers
  - Solution: enforce source/source_id consistency for traceability.

---

## Orchestration with other modules

- UDL: stores ETL output as UDL nodes.
- AI: can later consume UDL content for retrieval-grounded responses.


