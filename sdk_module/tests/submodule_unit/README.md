## tests / submodule_unit

### What belongs here

Fast, deterministic tests that validate module behavior in isolation:
- config validation
- ETL/UDL contracts
- workflow input validation
- error wrapping behavior

### How it connects to other modules

- Exercises foundation/domain/ai/etl/udl behavior without depending on external systems.

### Common errors and fixes

- Flaky tests: remove time/network dependencies and use stable fixtures/mocks.


