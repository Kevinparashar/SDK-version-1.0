# Security Policy — ITSM SDK (Internal)

## WHY

This SDK integrates with:
- LLM providers / AI gateways
- enterprise APIs (ticketing, collaboration, content systems)
- databases

Security issues in an SDK spread quickly across many services. This policy sets minimum expectations.

## WHAT

This document covers:
- how to report vulnerabilities
- secure coding requirements
- secrets handling
- logging and data handling constraints

## HOW (Reporting)

### Reporting a vulnerability

- Do not open public issues.
- Report internally using your organization’s security channel/process.
- Include:
  - summary
  - impact scope
  - reproduction steps
  - suggested fix if available

### Severity guidelines (internal)

- Critical: credential leakage, RCE, tenant isolation failures, data exfiltration
- High: auth bypass, SQL injection, sensitive data logging
- Medium: DOS issues, misconfigurations
- Low: minor hardening gaps

## Secure coding requirements

### Secrets and credentials

- Never commit secrets to git.
- Use environment variables or secret managers.
- Ensure logs never print secrets.

### Data handling

- Treat ticket data and knowledge-base content as sensitive.
- Avoid storing raw PII without explicit authorization and masking strategy.

### Dependencies

- Pin dependencies once stable.
- Monitor and remediate vulnerabilities in dependencies.

### AI-specific considerations

- Apply prompt injection awareness and input sanitization.
- Use allow-lists for tools/actions if agent tool-calling is introduced.
- Implement rate limits and request shaping for provider safety.


