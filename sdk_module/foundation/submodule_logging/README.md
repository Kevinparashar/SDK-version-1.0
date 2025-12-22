## foundation / submodule_logging

### What belongs here

Logging primitives used across the SDK: formatting, handlers, log level mapping, and “how to log” conventions for SDK code.

### Maps to real SDK code

- `src/itsm_sdk/foundation/logger.py`

### How it connects to other modules

- All modules should use foundation logging consistently (infra/domain/ai/etl/udl).

### Key keywords / parameters

- LOG_LEVEL: controls verbosity across the SDK.
- LOG_FILE: file output destination (if enabled).

### Common errors and fixes

- File logging not working: ensure path exists + permissions.
- No logs / wrong verbosity: validate LOG_LEVEL and logger initialization order.


