## domain / submodule_models

### What belongs here

Business entities and domain vocabulary for ITSM (tickets, enums, classifications).

### Maps to real SDK code

- `src/itsm_sdk/domain/models.py`

### How it connects to other modules

- Alembic migrations must reflect schema changes to models.
- Repositories operate on these models.
- AI may use model fields and enums for triage/routing decisions.

### Key keywords / parameters

- TicketPriority, TicketCategory: standardized classification
- created_at/updated_at: operational traceability

### Common errors and fixes

- Enum/schema mismatch: treat changes as migrations and validate upgrade paths.


