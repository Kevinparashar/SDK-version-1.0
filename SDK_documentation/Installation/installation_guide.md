# Installation Guide (SDK Version 1.0)

This installation guide is written to be **granular** and **new-joiner friendly** while staying **documentation-first**.

## WHY

Installation must be standardized so:
- every developer runs the SDK in a consistent environment
- dependency conflicts and “works on my machine” issues are minimized
- AI and DB configuration is predictable and supportable

## WHAT

To use this SDK locally, you need:
- A supported Python runtime (match the SDK’s required baseline)
- Dependency installation from `requirements.txt`
- Environment configuration for:
  - AI gateway credentials and model routing
  - Database connectivity (PostgreSQL)
  - Logging location and verbosity
- Database schema migrations applied (so tables exist)

## HOW

Recommended mental model of installation:
1) Create a clean Python environment for the SDK (isolated from system packages)
2) Install dependencies for runtime + tooling
3) Configure the environment (secrets are never committed)
4) Validate the install by running an example and running tests

## STEPS (granular checklist)

### Step A — Environment preparation
- Confirm Python version meets the SDK baseline.
- Confirm the IDE uses the correct interpreter (project environment).
- Confirm you can install dependencies without global conflicts.

### Step B — Dependencies
- Install the SDK dependencies listed in `requirements.txt`.
- If you see dependency resolver conflicts, do not “force install”; fix versions and reinstall in a clean environment.

### Step C — Configuration
- Use `env.example` as the configuration contract.
- Set the database fields to point to your Postgres.
- Set the AI gateway fields to point to your gateway/provider setup.
- Set logging fields so logs are visible in local development.

### Step D — Database readiness
- Ensure PostgreSQL is running and reachable from your machine.
- Apply migrations so domain tables exist.

### Step E — Validate
- Run one example to confirm the SDK initializes.
- Run unit tests.
- Run integration tests only when your DB environment is configured.

## COMMON ERRORS (and why they happen)

### Dependency conflicts
ERROR
- Packages fail to install or import.
WHY
- Mixed environments (system python + venv)
- Conflicting versions between libraries (common in AI stacks)
SOLUTION
- Recreate environment from scratch and reinstall.
- Pin versions once stable for the team.

### Database connection failures
ERROR
- Cannot connect to PostgreSQL.
WHY
- DB not running, wrong host/port, wrong credentials, firewall/VPN, TLS mismatch
SOLUTION
- Validate DB reachability and credentials.
- Confirm migrations have been applied.

### AI gateway authentication/model errors
ERROR
- Unauthorized, missing key, model not available, rate limiting
WHY
- Missing credentials, wrong model name, quota limits, provider mismatch
SOLUTION
- Validate environment configuration.
- Add backoff/retry strategy in production usage.

## IMAGES

This folder includes an installation steps image to help beginners.
- `install_steps.png` is a placeholder in this environment.
- Use `install_steps.svg` for the actual diagram.


