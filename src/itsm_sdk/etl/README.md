# `src/itsm_sdk/etl/` — README

This folder contains the **ETL / ingestion pipeline** of the SDK.

In an ITSM AI SDK, ETL is where you:
- ingest content from enterprise sources (SharePoint, Google Drive, Jira, Teams, Slack, PDFs)
- extract text + metadata
- normalize + validate it
- prepare it for storage in the UDL layer (`src/itsm_sdk/udl/`)

---

## Current status

This folder contains a **minimal working reference implementation**:
- `pipeline.py`: normalizes raw records into a canonical ETL document contract

It is designed to be extended with real connectors/parsers/validators as the SDK matures.

---

## Recommended sub-structure (when you implement ETL)

- Suggested sub-areas (to be created when you implement full ETL):
  - connectors (source-specific pull/webhook connectors)
  - parsers (PDF/DOCX/OCR extractors)
  - normalization (canonical schemas + mapping)
  - validation (schema checks, DLQ/quarantine behaviors)
  - pipelines (orchestration, batch vs streaming)

---

## How ETL connects to other layers

- ETL outputs data into **UDL** (`src/itsm_sdk/udl/`)
- AI retrieval workflows use UDL (or vector DB) as knowledge source
- Infra may provide queues/streams/caches to scale ETL

---

## Adding ETL code safely (step-by-step)

1. Define a canonical output schema (what does “a document” look like?)
2. Implement one connector end-to-end (e.g., Jira issues → normalized blocks)
3. Add tests with recorded fixtures (never rely on live APIs in unit tests)
4. Add observability: correlation IDs, structured logs, metrics

---

## Common errors and fixes

- **Large file memory errors**
  - Stream content and chunk rather than loading entire files.

- **Rate limiting**
  - Add backoff + retry; queue work; track checkpoints for incremental sync.


