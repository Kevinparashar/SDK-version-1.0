## ai / submodule_agno

### What belongs here

Optional integration guidance for plugging an external agent framework (Agno) into the SDK via an adapter pattern.

### Maps to real SDK code

- `src/itsm_sdk/ai/agno_adapter.py`

### How it connects to other modules

- Sits beside (not inside) the core agent/workflow approach.
- The SDK stays stable while the external framework API may vary; the adapter isolates that change.

### Key keywords / parameters

- agno_agent: external agent instance passed in by integrators
- supported invocation patterns: callable / run / arun (depending on the framework)

### Common errors and fixes

- Framework not installed: install the agreed package version and pin it.
- Interface mismatch: wrap the external agent to match the adapter’s expected calling pattern.


