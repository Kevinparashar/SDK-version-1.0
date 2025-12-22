## foundation / submodule_errors

### What belongs here

SDK-wide error taxonomy and exception patterns:
- stable exception classes for consumers
- wrapping third-party exceptions at module boundaries
- consistent error messaging practices

### Maps to real SDK code

- `src/itsm_sdk/foundation/exceptions.py`

### How it connects to other modules

- Infra should convert DB driver/ORM errors into DatabaseError.
- AI should convert provider/gateway failures into AIError.
- Domain should avoid leaking raw SQLAlchemy/driver exceptions.

### Key keywords / parameters

- Error taxonomy: ConfigurationError, DatabaseError, AIError, ValidationError

### Common errors and fixes

- Leaking third-party errors: wrap exceptions at boundaries and re-raise SDK errors.
- Unclear troubleshooting: include “what failed” + “what to check” in error messages.


