## ai / submodule_gateway

### What belongs here

Unified LLM access through a single gateway boundary:
- consistent request/response patterns
- centralized retry/backoff/rate-limit strategy (production)
- consistent error wrapping and logging

### Maps to real SDK code

- `src/itsm_sdk/ai/gateway.py`

### How it connects to other modules

- Workflow manager and agents call the gateway.
- Foundation config provides model/provider parameters.

### Key keywords / parameters

- LITELLM_API_KEY, LITELLM_MODEL
- temperature/max_tokens (if exposed): output shaping controls

### Common errors and fixes

- Unauthorized/model not found: validate credentials and model identifier.
- Rate limit/timeouts: implement backoff and timeouts at the gateway boundary.


