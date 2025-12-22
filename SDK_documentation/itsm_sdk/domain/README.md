# Child: `src/itsm_sdk/domain/` — Domain Layer Documentation

## WHY

The domain layer defines “what ITSM means” in the SDK:
- entities (Ticket/Incident/Change)
- repository interfaces and business rules

## WHAT (files)

Typical file meaning:
- models: schema-level representation of domain entities
- repositories: CRUD and query patterns for those entities
- adapters/services (future): platform mappings (Jira/ServiceNow)

## HOW (integration)

- Domain uses infra sessions/clients to access storage and external platforms.
- AI uses domain data to provide better context (structured ticket info).

## APPROACH

Rules:
- keep business meaning here (not connection details)
- keep interfaces stable (SDK users depend on them)
- convert low-level failures into domain/SDK errors

## STEPS (adding a new domain entity)

1. Define entity fields and constraints
2. Add repository methods
3. Create migration when schema changes
4. Add unit tests and (optional) integration tests
5. Update docs

## ERROR → SOLUTION

- Schema mismatch or missing tables
  - Solution: create/apply migrations and validate environment parity.


