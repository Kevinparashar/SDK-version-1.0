# ITSM SDK (SDK Version 1.0) — Onboarding & Operating Guide (No-Code README)

This `README.md` is intentionally **code-free**. It is written so a new team member can understand:
- what this SDK is
- how to read it (step-by-step)
- how folders/files integrate and the “flow”
- how to extend it correctly (new files/folders/modules)
- how to troubleshoot typical issues (Python, dependencies, AI, DB, API, internal messaging, cloud)
- how documentation should be written and maintained

If you need “exact terminal commands,” keep those in separate docs under `docs/` so this root README stays code-free.

---

## Table of Contents

1. Purpose and what “SDK” means in our context
2. Who should read this and in what order
3. High-level architecture and data/control flow
4. Repository map (folders and responsibilities)
5. How to use the SDK (conceptual steps)
6. How to extend the SDK (adding new files, folders, modules)
7. Versioning, compatibility, and dependency management
8. Testing and quality gates
9. Database and migrations (PostgreSQL + Alembic)
10. AI layer (LiteLLM, LangChain, Agents, Agno integration strategy)
11. API integrations (REST/OAuth/Webhooks) patterns
12. Internal communication (NATS) patterns
13. Cloud/production readiness notes
14. Troubleshooting playbook (common errors and fixes)
15. Documentation rules (how we keep docs production-grade)

---

## 1) Purpose and what “SDK” means in our context

This SDK is a **reusable developer toolkit** for building AI-integrated solutions in the ITSM domain.

In our NextGen ITSM department, the SDK’s job is to provide:
- **Stable interfaces** for common ITSM + AI use cases (ticket triage, response generation, workflow execution)
- **Standardized integration patterns** for enterprise systems (DB, APIs, internal messaging)
- **Production-minded foundations**: configuration, logging, error taxonomy, migrations, tests, examples

What this SDK is not (yet):
- a full product application
- a UI
- a complete ETL/UDL implementation (those layers are scaffolded and documented for expansion)

---

## 2) Who should read this and in what order (new joiner path)

### Recommended reading order

1. This root `README.md` (this file)
2. `src/itsm_sdk/README.md` (package overview and layering rules)
3. Layer docs:
   - `src/itsm_sdk/foundation/README.md`
   - `src/itsm_sdk/infra/README.md`
   - `src/itsm_sdk/domain/README.md`
   - `src/itsm_sdk/ai/README.md`
4. `alembic/README.md` (DB migrations lifecycle)
5. `examples/README.md` (how developers are expected to use the SDK)
6. `tests/README.md` (how to validate changes)
7. `docs/OPERATIONS_TROUBLESHOOTING.md` (on-call / production failures playbook)

### What a new joiner should be able to do after reading
- Understand how to initialize and use the SDK safely
- Understand where to add new capabilities (and where not to)
- Understand how AI calls are routed and controlled
- Understand DB access patterns and migrations
- Debug common failures quickly

---

## 3) High-level architecture and data/control flow

### Layers (from bottom to top)

- **Foundation**: configuration, logging, error taxonomy, lifecycle entry point
- **Infrastructure**: DB connections and (future) messaging/network clients
- **Domain**: ITSM business models and repositories/services
- **AI**: gateway, workflows, agent behaviors, optional agent-framework adapters
- **ETL (placeholder)**: ingestion/processing pipeline scaffolding and rules
- **UDL (placeholder)**: unified knowledge storage scaffolding and rules

### Typical runtime flow (conceptual)

1. A developer creates configuration (usually from environment variables)
2. The developer initializes the SDK lifecycle (start/close)
3. AI features:
   - Prompt/workflow logic is assembled in the AI layer
   - Model execution is routed through the AI gateway (LiteLLM)
4. Data access:
   - Domain repositories operate on domain models
   - Infrastructure provides the DB session/connection
5. Observability:
   - Logging provides traceability for operations and failures
   - Errors use a consistent exception taxonomy

---

## 4) Repository map (folders and responsibilities)

### Root-level folders

- `src/itsm_sdk/`: the installable SDK package (all actual SDK logic lives here; repo uses `src/` layout)
- `examples/`: runnable examples that show correct usage patterns
- `tests/`: unit and integration tests
- `alembic/`: migrations folder for PostgreSQL schema changes
- `docs/`: deep-dive and operational documentation
- `logs/`: local log output location (for development)

### Inside `src/itsm_sdk/`

- `src/itsm_sdk/foundation/`: config, logger, exceptions, SDK lifecycle entry
- `src/itsm_sdk/infra/`: DB manager and future infrastructure clients
- `src/itsm_sdk/domain/`: ITSM models and repositories
- `src/itsm_sdk/ai/`: gateway/workflow/agent code and optional Agno adapter
- `src/itsm_sdk/etl/`: placeholder with documented future structure and practices
- `src/itsm_sdk/udl/`: placeholder with documented future structure and practices

Each of these directories has its own `README.md` explaining:
- what the folder means
- the files inside it
- how it connects to other folders
- how to extend it safely
- common errors and fixes

---

## 5) How to use the SDK (conceptual steps)

### Local usage steps (no commands in this README)

1. Create a local Python environment (virtual environment recommended)
2. Install dependencies from `requirements.txt`
3. Configure environment variables (copy `env.example` to your real environment config)
4. Ensure PostgreSQL is installed and reachable (for DB-related features)
5. Apply migrations (Alembic) so tables exist
6. Run an example from `examples/` to validate the setup

For the “exact command sequence”, create a separate doc under `docs/` (or team wiki) and link it from here.

---

## 6) How to extend the SDK (adding new files, folders, modules)

### 6.1 Golden rules for adding anything new

- **Choose the correct layer first**
  - Foundation: shared primitives used by everything
  - Infra: “how we connect” to systems (DB, messaging, HTTP clients)
  - Domain: ITSM meaning (Ticket/Incident/Change)
  - AI: agents/workflows/prompting + model routing
  - ETL/UDL: ingestion and unified knowledge storage (future expansion)

- **Keep dependencies directional**
  - Foundation should not depend on AI/Domain/Infra implementations
  - Domain should not depend on AI
  - AI can depend on Domain (for structured ticket context) but avoid circular imports

- **Prefer dependency injection**
  - Pass config/logger/clients into constructors rather than importing globally.

- **Document the change**
  - Update the folder `README.md` where you made the change.
  - Update root docs if the architecture flow changed.

- **Add tests**
  - Unit test: fast, mocked dependencies.
  - Integration test: only when real systems matter (DB, messaging).

### 6.2 Adding a new file in an existing folder (standard checklist)

1. Write the purpose first (top-of-file docstring or design note)
2. Choose a small public interface (class/function) that won’t break easily
3. Add type hints and predictable error types
4. Ensure logs are helpful and not noisy
5. Add tests and update docs

### 6.3 Adding a brand-new folder (when you must)

Create a new folder only when:
- the code is large enough to justify separation
- the folder represents a clear architectural boundary

When you create it:
- add `README.md` describing its role, file types, extension rules, and troubleshooting
- decide dependencies and enforce them (avoid circular imports)
- add a minimal example and at least one unit test

---

## 7) Versioning, compatibility, and dependency management

### Versioning expectations

- Use semantic versioning:
  - Major: breaking change to public API
  - Minor: backward-compatible features
  - Patch: backward-compatible bug fixes

### Dependency strategy

- `requirements.txt` is the runtime dependency list.
- Keep dependencies minimal in foundation; concentrate heavier dependencies in AI/infra where needed.
- Pin and stabilize versions once the team starts consuming the SDK broadly.

---

## 8) Testing and quality gates

### Test categories

- Unit tests:
  - run fast
  - mock external services (LLMs, DB)
  - validate input validation, prompt rendering, error conversion, and logic

- Integration tests:
  - hit PostgreSQL or other real dependencies
  - may be skipped unless the environment is configured

### Quality gates (recommended for CI/CD)

- Linting and formatting
- Type checking
- Unit tests required
- Integration tests optional but recommended for main branch

---

## 9) Database and migrations (PostgreSQL + Alembic)

### What lives where

- DB connection lifecycle is in `src/itsm_sdk/infra/`
- Domain models are in `src/itsm_sdk/domain/`
- Migrations are in `alembic/`

### Common operational rule

If a developer changes a domain model that impacts the schema:
- create a migration
- apply it locally
- add or update an integration test if appropriate

---

## 10) AI layer (LiteLLM, LangChain, Agents, Agno strategy)

### What we standardize

- All model calls should go through the **AI gateway** (LiteLLM wrapper).
- Workflows should be defined in a way that is testable and stable (template workflows are the starter pattern).
- Agents should expose stable SDK-facing methods (triage, generate response, etc.).

### Agno integration strategy

Management decided “Agno for agents.” This repo provides:
- a stable SDK agent interface for today
- an adapter template for Agno wiring once your team pins the exact Agno version/API

This avoids locking the entire SDK to a moving agent framework dependency.

---

## 11) API integrations (REST/OAuth/Webhooks) patterns

When integrating enterprise systems (ServiceNow/Jira/SharePoint/Teams/Slack):

- Prefer a dedicated infra client module per system
- Centralize auth handling and token refresh logic
- Implement retry/backoff for rate limits
- Normalize external payloads into domain/ETL schemas
- Log correlation IDs so issues can be traced end-to-end

---

## 12) Internal communication (NATS) patterns

This SDK currently documents NATS patterns but does not ship a NATS client module yet.

Recommended when you add it:
- create an infra messaging client module
- expose publish/subscribe/request-reply interfaces
- add connection health checks, backoff, and durable subscription strategies

See `docs/OPERATIONS_TROUBLESHOOTING.md` for typical NATS failures and fixes.

---

## 13) Cloud/production readiness notes

This SDK is structured for production, but deploying it in cloud requires:
- secrets management (never commit secrets)
- network security (DB reachable only via secure routes)
- TLS everywhere (DB and APIs)
- logging aggregation and metrics
- upgrade strategy and migrations discipline

See `docs/OPERATIONS_TROUBLESHOOTING.md` for cloud failure patterns.

---

## 14) Troubleshooting playbook (common errors and fixes)

For a full operational playbook, read:
- `docs/OPERATIONS_TROUBLESHOOTING.md`

This README’s quick troubleshooting index:

- **Dependency/version issues**: conflicting installs, wrong interpreter, broken environment
- **Python import/name errors**: missing package init files, circular imports, wrong module paths
- **Async issues**: blocking calls, event loop misuse
- **Database issues**: connectivity, missing migrations/tables, enum/schema mismatches
- **AI issues**: auth, model name, rate limits, workflow input mismatch
- **API issues**: OAuth/permissions, rate limits, webhook validation problems
- **Internal comms**: NATS connection/auth/consumer lag patterns
- **Cloud**: secrets, networking, TLS, environment parity

---

## 15) Documentation rules (mandatory)

### Documentation must be:
- **Accurate**: updated in the same PR as code changes
- **Layered**: docs reflect the folder/layer boundaries
- **Actionable**: every “common error” includes likely causes and fixes
- **New-joiner friendly**: assume no SDK-building experience

### Where docs belong

- Root `README.md`: onboarding map and conceptual flow (no code)
- Folder `README.md`: folder-specific meaning + extension rules + troubleshooting
- `docs/`: deeper guides and operational runbooks (may contain command details if needed)


