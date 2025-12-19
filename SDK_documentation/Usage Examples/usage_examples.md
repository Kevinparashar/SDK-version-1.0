# Usage Examples (Conceptual) — SDK Version 1.0

This document is “code-free” and focuses on patterns and outcomes.

## WHAT

This SDK supports usage flows such as:
- initializing the SDK runtime
- running an AI workflow (templated prompt execution)
- using an ITSM agent to triage a ticket or generate a response
- accessing domain data through repository patterns (DB-backed)

## HOW

### Flow 1 — First-day validation
- Goal: confirm the environment and configuration are correct.
- Approach:
  - initialize SDK
  - run a small example script
  - run unit tests

### Flow 2 — AI workflow execution
- Goal: run a named workflow using templated inputs.
- Approach:
  - register a workflow template with required inputs
  - call workflow execution with the necessary input values
  - handle AI errors and retry strategies as needed

### Flow 3 — Ticket triage
- Goal: classify a ticket’s priority/category and provide an explanation.
- Approach:
  - send ticket text and metadata to the agent
  - receive a structured result
  - store decisions (optional) in the database for auditing

### Flow 4 — DB-backed ticket CRUD
- Goal: create/update/search tickets through repository patterns.
- Approach:
  - ensure migrations are applied
  - create DB session through infrastructure layer
  - use repository methods for CRUD

## APPROACH

Standard practices:
- prefer SDK-level interfaces over internal imports
- centralize model calls through the AI gateway
- keep DB operations in repositories (not scattered across AI logic)
- treat migrations as mandatory for schema changes

## COMMON USE CASES

- Ticket summarization and response drafting
- Ticket classification and routing suggestions
- Workflow-driven ITSM automation steps (approval prompts, escalation prompts)
- Creating a standard path for future integrations (ServiceNow/Jira/Teams/Slack/SharePoint)

## IMAGES

This folder includes a “conceptual example flow” image:
- `example_code.png` is a placeholder in this environment.
- Use `example_code.svg` for the actual diagram.


