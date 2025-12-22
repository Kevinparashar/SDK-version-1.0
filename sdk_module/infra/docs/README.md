# Module: infra — Documentation

## Overview (concise)

The infra module contains SDK infrastructure integrations: how the SDK connects to external systems.
Currently it focuses on PostgreSQL connectivity. This is the right place to add future clients such as NATS, HTTP APIs, Redis, etc.

---

## Key `.py` files and what they do

### `src/itsm_sdk/infra/database.py`
WHAT IT DOES
- Builds and manages the database engine and sessions.
- Encapsulates connection pooling behavior.

IMPORTANT KEYWORDS / PARAMETERS
- DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD (from foundation Config)
- Pool sizing concepts: pool_size, max_overflow (important for production stability)

HOW IT INTERACTS
- Domain repositories require sessions created by the database manager.
- Foundation logger is used for observability and error reporting.

COMMON ERRORS / SOLUTIONS
- Error: connection refused / authentication failed
  - Solution: validate DB reachability, credentials, VPN/firewall, and TLS requirements.
- Error: “Database not initialized”
  - Solution: initialize the DB manager before requesting sessions (or use lazy init orchestration).

---

## Orchestration with other modules

- Foundation: provides config + logger + error taxonomy.
- Domain: uses infra sessions for CRUD operations.
- AI: may later use infra for retrieval and tool integrations (e.g., searching UDL or ticketing APIs).

---

## Documentation update rule (module-level)

If infra clients or connection strategies change:
- update this README with new parameters and failure modes
- update `sdk_module/images/folder_structure.svg` if the module structure changes

