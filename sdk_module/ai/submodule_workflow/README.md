## ai / submodule_workflow

### What belongs here

Workflow orchestration for repeatable AI tasks:
- template workflows with explicit inputs
- predictable outputs and validation
- safe execution through the AI gateway

### Maps to real SDK code

- `src/itsm_sdk/ai/workflow.py`

### How it connects to other modules

- Uses the AI gateway to execute rendered prompts.
- Can be extended to use Domain + UDL context as inputs.

### Key keywords / parameters

- workflow_name: stable identifier for the workflow
- input_variables: required inputs that callers must provide
- template: deterministic prompt template contract

### Common errors and fixes

- Missing required inputs: keep workflow contracts explicit and validated.
- Workflow drift: version workflows when changing inputs/behavior.


