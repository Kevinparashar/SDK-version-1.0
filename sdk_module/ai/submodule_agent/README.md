## ai / submodule_agent

### What belongs here

ITSM-specific AI behaviors (agent responsibilities), for example:
- ticket triage (priority/category/routing hints)
- response drafting
- enrichment and summarization patterns

### Maps to real SDK code

- `src/itsm_sdk/ai/agent.py`

### How it connects to other modules

- Calls AI gateway (directly or via workflows).
- Can be extended to fetch context from Domain repositories and UDL retrieval.

### Key keywords / parameters

- ticket_description: primary input for triage
- metadata/context: additional information used to reduce hallucination and improve routing

### Common errors and fixes

- Inconsistent outputs: standardize output schema and validate results.
- Missing grounding context: integrate UDL retrieval and enforce citation/traceability policies.


