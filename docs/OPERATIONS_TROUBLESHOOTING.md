# Operations & Troubleshooting Playbook (AI / Python / DB / API / NATS / Cloud)

This document is written for **new joiners** and **on-call engineers**.

It explains:
- common error types in an AI-integrated ITSM SDK
- likely root causes
- how to diagnose quickly
- how to fix safely

---

## 1) General Python & Project Issues

### 1.1 “Module not found”
**Symptoms**
- `ModuleNotFoundError: No module named 'itsm_sdk'`

**Likely causes**
- virtual environment not activated
- VS Code interpreter points to system python
- package not installed editable

**Fix**
- Activate venv, then:
  - `pip install -r requirements.txt`
  - `pip install -e .`

### 1.2 Version conflicts
**Symptoms**
- `ImportError`, `AttributeError` in third-party libs
- inconsistent behavior across machines

**Likely causes**
- dependencies not pinned tightly enough
- mixed global + venv installs

**Fix**
- delete and recreate venv
- re-install dependencies from `requirements.txt`
- pin versions once the team stabilizes dependencies

---

## 2) AI (LiteLLM / LangChain / Agents)

### 2.1 LiteLLM provider/model errors
**Symptoms**
- auth errors (401/403)
- “model not found”
- rate limit errors (429)

**Likely causes**
- missing API key
- wrong model name
- provider quota exceeded

**Fix**
- verify `.env` contains correct `LITELLM_API_KEY` (and any provider-specific env vars)
- validate model name against provider docs
- add retry/backoff + request throttling

### 2.2 LangChain template issues
**Symptoms**
- `KeyError` during prompt format
- “Missing required workflow inputs”

**Likely causes**
- template expects variables not provided in `input_data`

**Fix**
- check workflow’s required `input_variables`
- pass all required fields

### 2.3 Agno integration issues (optional)
**Symptoms**
- `AgnoNotInstalledError`
- `NotImplementedError` from adapter

**Fix**
- confirm your org’s official Agno package + version
- install it and pin it
- implement `AgnoAgentAdapter.run()` for that pinned version’s API

---

## 3) Database (PostgreSQL / SQLAlchemy / Alembic)

### 3.1 Cannot connect to Postgres
**Symptoms**
- connection refused / timeout
- password authentication failed

**Fix**
- confirm Postgres is running
- verify `.env` DB values
- test `psql -U <user> -d <db>`

### 3.2 “Table does not exist”
**Symptoms**
- SQL errors when reading/writing

**Fix**
- run migrations:
  - `alembic upgrade head`

### 3.3 Alembic autogenerate shows nothing
**Fix**
- ensure models are imported in `alembic/env.py`

---

## 4) API Integrations (REST / OAuth / Webhooks)

### 4.1 401/403 Authentication errors
**Fix**
- validate credentials and scopes
- rotate secrets if compromised
- confirm system time is correct (token expiry issues)

### 4.2 429 Rate limiting
**Fix**
- exponential backoff
- queue requests (batch processing)
- incremental sync checkpoints

### 4.3 Webhook signature validation failures
**Fix**
- ensure correct secret
- validate payload canonicalization rules (provider-specific)
- log correlation IDs for traceability

---

## 5) Internal Communication / Messaging (NATS)

This SDK skeleton **does not implement NATS yet**, but production deployments commonly use NATS for:
- decoupling ingestion from processing
- streaming event pipelines
- replay/backfill

### Recommended approach
- When you implement it, add a new NATS client module under a new infra “messaging” package (for example, a nats client file inside that messaging package), plus a folder README + tests.
- Add an interface (publish/subscribe/request-reply).
- Add retry/backoff + connection health checks.

### Common NATS failures & fixes
- **Connection refused**
  - NATS server down, wrong host/port, TLS mismatch
- **Auth errors**
  - wrong creds, wrong JWT, permissions mismatch
- **Slow consumers**
  - add consumer groups, backpressure, durable subscriptions

---

## 6) Cloud & Deployment (AWS/Azure/GCP)

This SDK is currently a **local-development-ready skeleton**. For cloud:

### Common issues
- **Secrets not available**
  - use a secret manager (AWS Secrets Manager / Azure Key Vault / GCP Secret Manager)
- **Network policies**
  - DB not reachable due to VPC/Security Group/Firewall rules
- **TLS**
  - enforce TLS in-transit for DB and APIs

### Recommended approach
- build a minimal container image (later)
- define environment variables for config
- add health checks and structured logging


