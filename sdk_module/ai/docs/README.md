# Module: ai — Documentation

## Overview (concise)

The AI module standardizes how the SDK executes AI tasks:
- model execution routes through a gateway (LiteLLM wrapper)
- workflows use deterministic templates with input validation
- agents provide ITSM-focused behaviors (triage/response)
- optional adapter exists for Agno agent framework integration

---

## Key `.py` files and what they do

### `src/itsm_sdk/ai/gateway.py`
WHAT IT DOES
- Central AI gateway for LLM execution.
- Prevents direct provider calls scattered across the codebase.

IMPORTANT KEYWORDS / PARAMETERS
- LITELLM_API_KEY: gateway/provider credential
- LITELLM_MODEL: model routing key
- temperature/max_tokens: behavior tuning knobs (if exposed to consumers)

HOW IT INTERACTS
- Workflows and agents call the gateway to execute prompts.
- Logging happens via foundation logger.

COMMON ERRORS / SOLUTIONS
- Error: unauthorized / model not found
  - Solution: validate credentials and model naming conventions.
- Error: rate limiting
  - Solution: implement backoff/retry patterns at gateway boundary for production.

### `src/itsm_sdk/ai/workflow.py`
WHAT IT DOES
- Workflow manager that registers template workflows and executes them.

IMPORTANT KEYWORDS / PARAMETERS
- workflow_name: stable identifier
- template: deterministic prompt template
- input_variables: required workflow parameters

HOW IT INTERACTS
- Renders a prompt from inputs (LangChain PromptTemplate if available).
- Executes through the AI gateway.

COMMON ERRORS / SOLUTIONS
- Error: missing required workflow inputs
  - Solution: provide all required inputs and keep workflow contracts backward compatible.

### `src/itsm_sdk/ai/agent.py`
WHAT IT DOES
- Provides ITSM-specific behavior: triage and response generation.

IMPORTANT KEYWORDS / PARAMETERS
- ticket_description and metadata: core inputs for triage
- context: optional enrichment information

HOW IT INTERACTS
- Calls the gateway and workflows to generate outputs.
- Can be extended to incorporate domain and UDL context later.

### `src/itsm_sdk/ai/agno_adapter.py`
WHAT IT DOES
- Wraps an agent-framework instance behind a stable SDK pattern.

IMPORTANT KEYWORDS / PARAMETERS
- agno_agent: external agent instance passed in by integrators
- supported call patterns: arun/run/callable

HOW IT INTERACTS
- Used only when a team chooses to plug in Agno.

COMMON ERRORS / SOLUTIONS
- Error: Agno not installed
  - Solution: install the agreed package version and standardize its API usage across the org.
- Error: agent interface unsupported
  - Solution: provide an agent with arun/run/callable behavior or implement a stable wrapper.

---

## Orchestration with other modules

- Foundation: config/logging/errors
- Domain: provides ticket structures and repository access patterns (optional enrichment)
- UDL: future retrieval grounding knowledge store (planned extension)


