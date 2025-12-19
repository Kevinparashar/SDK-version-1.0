# Troubleshooting Guide — SDK Version 1.0

This guide is designed to help engineers resolve issues quickly across:
- Python runtime
- dependency/version management
- AI gateway/workflows/agents
- database and migrations
- API integrations
- internal messaging patterns (NATS)
- cloud deployment environment concerns

## WHAT

Troubleshooting is split into:
- symptom identification
- likely root causes
- validation steps
- solution steps

## ERROR → SOLUTION (high-level categories)

### Python errors
ERROR
- import errors, name errors, module not found, circular imports
SOLUTION
- confirm environment isolation
- verify package layout and folder boundaries
- reduce circular dependencies by enforcing layer direction

### Dependency/version errors
ERROR
- installation conflicts, missing packages, incompatible versions
SOLUTION
- recreate a clean environment and reinstall
- stabilize versions and pin them as the SDK matures

### AI errors (gateway/workflows/agents)
ERROR
- unauthorized, model not found, rate limiting, workflow template mismatch
SOLUTION
- validate configuration
- validate workflow input variables
- implement backoff and request shaping for production use

### Database errors
ERROR
- cannot connect, table missing, migration failure
SOLUTION
- confirm DB reachability
- apply migrations and keep schema consistent

### API integration errors
ERROR
- 401/403, 429, webhook validation failures
SOLUTION
- validate auth scopes and token refresh logic
- add rate limit handling and retry patterns
- validate webhook signature and payload canonicalization

### NATS/internal communication errors (pattern-level)
ERROR
- connection refused, auth failures, consumer lag
SOLUTION
- validate server availability and credentials
- implement backpressure and durable subscriptions

### Cloud environment errors
ERROR
- secrets not available, network blocks, TLS issues, environment drift
SOLUTION
- move secrets into secret manager
- validate network routes and TLS requirements
- enforce environment parity and observability

## APPROACH

When troubleshooting:
1. Identify which layer failed (foundation/infra/domain/ai).
2. Validate configuration and environment parity first.
3. Use logs to find the first failure and the root cause chain.
4. Fix the root cause and add a test or doc note to prevent recurrence.

For a deeper operations playbook, refer to:
- `docs/OPERATIONS_TROUBLESHOOTING.md`


