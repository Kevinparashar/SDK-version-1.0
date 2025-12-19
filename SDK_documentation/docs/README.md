# Parent: `docs/` — Deep Documentation & Runbooks

## WHY

This folder holds detailed documentation that should not clutter the root README:
- operational runbooks
- troubleshooting playbooks
- architecture deep dives
- design decisions

## WHAT

Children:
- markdown documents (operational and architectural)

## HOW (integration)

Docs should link to:
- the relevant folder documentation under `SDK_documentation/`
- the real source folders under the repository (so engineers can find the code)

## APPROACH

Rules:
- Keep docs accurate and version-aligned with code changes.
- Prefer “actionable” docs: every failure pattern should list causes and solutions.

## ERROR → SOLUTION

If docs become outdated:
- Solution: update docs in the same PR as the code change; treat docs as part of the deliverable.


