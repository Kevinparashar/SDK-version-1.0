# `src/itsm_sdk/ai/` — README

This folder contains **AI-facing SDK components**:
- the LLM gateway (`AIGateway`) powered by **LiteLLM**
- workflow orchestration (`WorkflowManager`) using **LangChain prompt templates**
- the starter ITSM agent (`ITSMAgent`)
- optional adapter patterns for **Agno**

---

## Files in this folder

- **`gateway.py`**
  - `AIGateway` wraps LiteLLM.
  - Key point: LiteLLM calls are run using `asyncio.to_thread()` so async SDK users don’t block the event loop.

- **`workflow.py`**
  - `WorkflowManager` supports **template workflows**:
    - register a named template with required input variables
    - run it → prompt is rendered (LangChain `PromptTemplate` if installed) → executed via `AIGateway`
  - This keeps **enterprise control**: LangChain formats prompts, LiteLLM executes model calls.

- **`agent.py`**
  - `ITSMAgent` provides starter ITSM behaviors (triage + response generation).
  - This is the “default agent” if Agno isn’t installed.

- **`agno_adapter.py`**
  - Optional integration adapter for Agno.
  - It intentionally fails with a clear error if Agno isn’t installed or not wired.

- **`__init__.py`**
  - Marks folder as a package.

---

## How this folder connects to others

- Uses the foundation layer (under `src/itsm_sdk/foundation/`) for:
  - config (`Config`)
  - logging (`ITSMLogger`)
  - exceptions (`AIError`)

Later (as SDK grows), the AI layer commonly talks to:
- the domain layer for ticket / incident structures
- the infra layer for DB-backed retrieval and tool integrations
- the UDL layer for unified knowledge storage feeding retrieval

---

## Adding a new AI file (standard steps)

1. Decide what kind of AI component it is:
   - Gateway/provider integration → `gateway.py` style
   - Workflow logic (prompting + orchestration) → `workflow.py` style
   - Agent behavior (tool calling, memory, policy) → `agent.py` style

2. Define a stable interface
   - SDK users should not depend on internal agent framework specifics.

3. Keep execution centralized
   - LLM calls should go through `AIGateway` (so you can enforce policies, routing, logging).

4. Add tests
   - Unit test prompt rendering and error handling.
   - Avoid real LLM calls in tests; mock `AIGateway.generate`.

---

## Common errors and fixes

- **LiteLLM import error**
  - Install: `pip install litellm`
  - Ensure model/provider env vars are set as required by your provider.

- **LangChain not installed**
  - Install: `pip install langchain`
  - Without it, workflow templates still work via basic `str.format`, but you lose template validation features.

- **Agno adapter errors**
  - The adapter is a template. Pin Agno version and implement `AgnoAgentAdapter.run()` for that version’s API.


