## foundation / submodule_config

### What belongs here

Configuration responsibilities for the SDK “foundation” layer: environment variables, settings validation, and configuration defaults.

### Maps to real SDK code

- `src/itsm_sdk/foundation/config.py`

### How it connects to other modules

- Infra uses config for DB connectivity.
- AI uses config for model/provider selection.
- Logging may use config for log level and output location.

### Key keywords / parameters

- DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD
- LITELLM_API_KEY, LITELLM_MODEL
- LOG_LEVEL, LOG_FILE

### Common errors and fixes

- Missing env vars: validate `.env`/environment and required variables per environment.
- Wrong types (e.g., port not numeric): enforce validation and keep env files consistent.


