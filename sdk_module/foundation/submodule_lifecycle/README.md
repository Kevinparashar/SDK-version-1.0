## foundation / submodule_lifecycle

### What belongs here

SDK lifecycle and orchestration primitives:
- initialization rules
- shutdown/cleanup rules
- how SDK components (DB, AI, ETL/UDL) are created and managed

### Maps to real SDK code

- `src/itsm_sdk/foundation/sdk.py`

### How it connects to other modules

- Infra DB manager initialization typically happens during SDK initialize.
- AI gateway/workflows/agents are typically created through the SDK lifecycle.

### Key keywords / parameters

- initialize / close: lifecycle boundaries that must be followed by consumers

### Common errors and fixes

- Using components before initialize: enforce lifecycle usage and provide clear errors.
- Resource leaks (DB sessions not closed): ensure cleanup runs reliably.


