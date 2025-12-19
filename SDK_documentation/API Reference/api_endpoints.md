# API Endpoints (Public Interfaces) — SDK Version 1.0

This file lists the SDK’s public “endpoints” (Python interfaces).

## WHAT

### Foundation and lifecycle
- Main SDK lifecycle interface
  - Responsibility: initialize SDK runtime context and close resources safely.

### Configuration
- Configuration interface
  - Responsibility: define the configuration contract (AI + DB + logging) and validate inputs.

### Logging
- Logger interface
  - Responsibility: emit consistent logs for debugging and production observability.

### Errors
- Error taxonomy
  - Responsibility: provide stable, catchable error types for SDK users.

### Database access
- Database manager interface
  - Responsibility: create/manage DB connections and sessions.

### Domain models and repositories
- Ticket model
  - Responsibility: represent ITSM ticket state in a structured format.
- Ticket repository interface
  - Responsibility: provide CRUD operations and predictable database behavior.

### AI gateway
- AI gateway interface (LiteLLM-based)
  - Responsibility: execute model calls through a centralized gateway, enabling policy and routing control.

### Workflows
- Workflow manager interface
  - Responsibility: define and run prompt-template workflows with input validation.

### Agent behavior
- ITSM agent interface
  - Responsibility: provide ITSM-oriented operations like triage and response generation.

## HOW

Recommended usage path (conceptual):
1. Initialize SDK lifecycle.
2. Use workflows and agents for AI tasks.
3. Use domain repositories for DB-backed operations.
4. Use docs/runbooks for troubleshooting.

## EXAMPLES

This documentation intentionally avoids embedding code.
Use the `examples/` folder as the source of runnable usage patterns.

## ERROR HANDLING

Typical categories:
- AI errors: auth/model/rate limits, prompt template mismatches
- DB errors: connection failures, missing migrations/tables, schema drift
- API errors: OAuth/permissions/rate limits/webhook validation failures
- General errors: dependency conflicts, import/name errors, version mismatches

For full troubleshooting patterns, see:
- `docs/OPERATIONS_TROUBLESHOOTING.md`


