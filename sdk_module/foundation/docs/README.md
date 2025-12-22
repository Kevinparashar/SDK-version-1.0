# Module: foundation — Documentation

## Overview (concise)

The foundation module provides the SDK’s shared primitives:
- configuration contract and loading
- logging initialization and behavior
- exception taxonomy (stable error types)
- SDK lifecycle entry point

This module is the lowest layer. Everything else depends on it.

---

## Key `.py` files and what they do

### `src/itsm_sdk/foundation/config.py`
WHAT IT DOES
- Defines the configuration contract used by the SDK.
- Loads values from environment variables (and optional `.env`).

IMPORTANT KEYWORDS / PARAMETERS
- Database:
  - DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD
- AI gateway:
  - LITELLM_API_KEY, LITELLM_MODEL
- Logging:
  - LOG_LEVEL, LOG_FILE

HOW IT INTERACTS
- Used by `src/itsm_sdk/infra/database.py` to build DB connection strings.
- Used by `src/itsm_sdk/ai/gateway.py` to choose model/provider settings.
- Used by `src/itsm_sdk/foundation/logger.py` to determine log verbosity/output.

COMMON ERRORS / SOLUTIONS
- Error: missing or incorrect configuration values
  - Solution: validate environment configuration and keep it consistent across environments.

### `src/itsm_sdk/foundation/logger.py`
WHAT IT DOES
- Initializes a consistent logging interface for the SDK.

IMPORTANT KEYWORDS / PARAMETERS
- LOG_LEVEL: controls verbosity
- LOG_FILE: optional file output destination

HOW IT INTERACTS
- Used everywhere: SDK lifecycle, DB manager, repositories, AI gateway/workflows/agents.

COMMON ERRORS / SOLUTIONS
- Error: log file not created
  - Solution: ensure directory exists and process has write permissions.

### `src/itsm_sdk/foundation/exceptions.py`
WHAT IT DOES
- Defines stable exception types (SDK-wide taxonomy).

HOW IT INTERACTS
- Infra/domain/ai layers should raise SDK-specific errors rather than raw third-party errors.

COMMON ERRORS / SOLUTIONS
- Error: unhandled third-party exceptions leak to consumers
  - Solution: wrap/convert errors into SDK taxonomy at module boundaries.

### `src/itsm_sdk/foundation/sdk.py`
WHAT IT DOES
- The main SDK lifecycle entry point (initialize/close).

HOW IT INTERACTS
- Initializes logger and establishes a runtime context for other components.
- In mature SDKs, this file typically becomes the orchestrator/registry for DB/AI/ETL/UDL components.

COMMON ERRORS / SOLUTIONS
- Error: components used before initialization
  - Solution: enforce lifecycle usage patterns (initialize before use; close after use).

---

## Orchestration with other modules

Foundation enables:
- Infra: uses Config + Logger
- Domain: uses Logger + Errors
- AI: uses Config + Logger + Errors
- ETL/UDL: uses Config/Logger when introduced into lifecycle orchestration

---

## Documentation update rule (module-level)

If any foundation file changes:
- update this document (keywords/parameters and interaction notes)
- update `sdk_module/CHANGELOG.md` if consumer-facing behavior changes
 

