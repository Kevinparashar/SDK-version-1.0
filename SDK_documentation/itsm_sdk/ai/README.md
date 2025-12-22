# Child: `src/itsm_sdk/ai/` — AI Layer Documentation

## WHY

This layer standardizes AI integration for ITSM use cases:
- consistent LLM routing through a gateway (LiteLLM)
- predictable workflow execution (template-based approach, LangChain templating)
- stable agent behaviors for SDK users
- optional agent-framework integration (Agno strategy)

## WHAT (files)

Typical file meaning:
- gateway: centralized LLM call routing, logging, and failure handling
- workflow manager: prompt/workflow definitions and execution
- agent: ITSM-oriented behaviors (triage and responses)
- agno adapter: controlled integration point for an agent framework (once pinned)

## HOW (integration)

- Uses foundation for config/logging/error types.
- Can consume domain data (ticket metadata) for better prompts and decisions.
- Should not leak provider-specific details to SDK users; keep provider logic inside gateway.

## APPROACH

Rules:
- keep model calls centralized in the gateway
- prefer testable workflows (template workflows are easy to validate)
- introduce guardrails/policies as the SDK becomes production-grade

## STEPS (adding a new AI capability)

1. Decide if it’s a workflow, an agent behavior, or gateway/provider logic.
2. Keep the public interface stable and simple.
3. Add unit tests (mock gateway calls).
4. Update documentation with WHY/WHAT/HOW and failure patterns.

## ERROR → SOLUTION

Common AI failures:
- auth/model/limit failures: validate provider config and handle rate limits
- workflow input mismatch: require explicit workflow variables and validate inputs
- framework drift (Agno): pin version and implement adapter against that version’s API


