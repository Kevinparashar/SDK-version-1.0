# Child: `src/itsm_sdk/etl/` — ETL Layer Documentation (Scaffold)

## WHY

ETL is the bridge from enterprise knowledge sources into unified storage:
- extract content
- transform/normalize
- validate
- load into UDL

## WHAT

This layer is currently documented scaffolding; it is meant to be expanded incrementally.

## HOW (integration)

ETL writes to:
- `src/itsm_sdk/udl/` (Unified Data Layer)

AI retrieval can later read from:
- UDL or derived indexes (vector DB, text search)

## APPROACH

When implementing ETL, use:
- connector abstraction (source-specific)
- parsing/decoding layer (PDF/DOCX/OCR)
- normalization layer (canonical fields)
- validation layer (schema and quality)
- dead-letter/quarantine strategy

## STEPS (adding first ETL connector)

1. Define canonical output schema for a “document/message”.
2. Implement one source end-to-end.
3. Add deterministic fixtures for tests.
4. Add backoff/retry and incremental checkpoints.

## ERROR → SOLUTION

- rate limits: use backoff and batching
- huge files: stream and chunk; avoid loading everything into memory


