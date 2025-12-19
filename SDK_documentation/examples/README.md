# Parent: `examples/` — Usage Examples Documentation

## WHY

Examples show “the correct way” to use the SDK:
- initialization and shutdown lifecycle
- how to structure scripts for async usage
- how to validate environment setup quickly

## WHAT

Children:
- example files (scripts) demonstrating SDK usage

## HOW (integration)

Examples should use:
- configuration from environment
- SDK lifecycle initialization
- clean shutdown

## APPROACH

Rules:
- Keep each example small and focused.
- Prefer clarity over completeness.
- Examples should be runnable without editing SDK source code.

## STEPS (adding a new example)

1. Choose one capability to demonstrate (AI workflow, DB CRUD, etc.).
2. Keep the script minimal and predictable.
3. Document expected inputs/outputs in the example’s comments and in this folder doc.

## ERROR → SOLUTION

- Example fails due to missing env config
  - Solution: verify environment variables and DB/LLM credentials.
- Example fails due to missing migrations/tables
  - Solution: apply migrations before running DB examples.


