# Child: `src/itsm_sdk/infra/` — Infrastructure Layer Documentation

## WHY

Infrastructure code answers: “How do we connect to external systems?”
Examples:
- PostgreSQL connections
- internal messaging (NATS) clients (future addition)
- HTTP/API clients (future addition)

## WHAT (files)

Typical file meaning:
- database manager: creates engine/session, manages lifecycle and pooling
- clients: encapsulate external service calls and auth

## HOW (integration)

- Domain repositories consume infra sessions/clients.
- AI layer may use infra for retrieval or tool calls later.
- Foundation provides config/logging used by infra.

## APPROACH

Rules:
- build small clients with clear interfaces
- implement retries/backoff for transient failures
- keep secrets outside code (environment/secret manager)

## STEPS (adding an infra client)

1. Define the interface (what operations does the SDK need?)
2. Implement authentication and error conversion
3. Add unit tests (mock network)
4. Add integration tests if you have a safe test environment
5. Update docs

## ERROR → SOLUTION

- Connection/auth failures
  - Solution: validate credentials, network routes, TLS settings.
- Rate limiting
  - Solution: backoff, queues, and incremental sync.


