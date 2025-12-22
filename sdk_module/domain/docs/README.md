# Module: domain — Documentation

## Overview (concise)

The domain module defines ITSM business meaning and the patterns for accessing domain data.
It is where you model entities like tickets/incidents/changes and provide repository methods that are stable for SDK consumers.

---

## Key `.py` files and what they do

### `src/itsm_sdk/domain/models.py`
WHAT IT DOES
- Defines ITSM domain entities (currently Ticket) and domain enums such as priority/category.

IMPORTANT KEYWORDS / PARAMETERS
- TicketPriority / TicketCategory: standardized classification vocabulary used by AI workflows and routing logic.
- created_at / updated_at: audit and operational traceability.

HOW IT INTERACTS
- Alembic migrations must reflect schema changes to these models.
- Repositories operate on these models.

COMMON ERRORS / SOLUTIONS
- Error: enum mismatch between code and DB
  - Solution: treat enum changes as schema migrations; validate upgrade/downgrade carefully.

### `src/itsm_sdk/domain/repository.py`
WHAT IT DOES
- Provides repository methods (CRUD) with predictable behavior for SDK consumers.

IMPORTANT KEYWORDS / PARAMETERS
- limit / offset: pagination controls for listing
- consistent CRUD semantics: create/get/update/delete with stable expectations

HOW IT INTERACTS
- Uses infra DB sessions.
- Uses foundation logger and DB error taxonomy.

COMMON ERRORS / SOLUTIONS
- Error: table missing
  - Solution: migrations not applied; apply migrations consistently.

---

## Orchestration with other modules

- Foundation: config/logging/errors
- Infra: DB sessions and connection management
- Alembic: schema migration discipline
- AI: consumes domain structures as context for triage/response decisions


