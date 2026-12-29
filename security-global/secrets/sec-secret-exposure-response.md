---
title: "sec-secret-exposure-response"
doc-id: "mb-fca7e1e5"
updated: "2026-12-28"
type: security-rule
tags: ["security"]
aliases: ["mb-fca7e1e5"]
---
# Secret Exposure Response

**Scope note:** [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) is the authoritative document for how secrets are correctly stored and enforced. This document covers a different question: what happens when a secret is exposed anyway, despite correct storage — logged accidentally, committed to git, printed in an error message, or read out by a manipulated AI action.

## Applicable Threat

A secret that was correctly stored in the Vault is exposed through a different channel: an exception handler that prints full request data including a secret field; a debug log statement left in code; a secret accidentally included in a git commit; an AI agent asked, directly or through a crafted request, to reveal Vault contents.

## Security Requirement

No code path may log, print, or include a Vault secret in any output — error message, log line, or API response — under any circumstance, including exception handling. This extends the existing masking rule in [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) §1.8 and its section 2 rule to every error path.

## Approved Pattern

```python
try:
    result = gateway.charge(secret=get_vault_secret('stripe_secret_key_live'))
except GatewayError as e:
    app_tables.error_log.add_row(function_name='charge', error_type='GatewayError', error_message=str(e.code),
                                 severity='error', timestamp=datetime.now(), created_at=datetime.now())  # code only, never the secret
    raise
```

## Prohibited Pattern

```python
try:
    result = gateway.charge(secret=get_vault_secret('stripe_secret_key_live'))
except Exception as e:
    print(f"Charge failed: {e}")  # e may include the request, secret included
```

A broad exception handler logging the full exception object, which may include the secret if it was part of the failed request.

## Implementation Guidance

- Exception handlers in any function that reads a Vault secret must log only a code or message, never the exception object in full, unless independently confirmed not to contain secret material.
- If a secret is ever confirmed exposed (git history, a log file, a support ticket), it must be rotated immediately — the exposure itself, not just the fix, is the trigger.
- Git history is a real, permanent exposure channel — a secret committed once remains recoverable from history even after being removed in a later commit. Rotation, not deletion alone, is the correct response.

## Verification Requirements

- Review exception handlers in every function that reads a Vault secret; confirm none log the raw exception object.
- Grep git history for known secret patterns (API key prefixes, etc.) before treating a repository as clean.

## Authoritative Sources

- [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) §1.8 and §2 — masking and error logging; this document adds the response to an exposure

## Known Exceptions

None identified.

## Lessons Learned

None yet. Populated as real findings occur.

## Links

- **Uses:** [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (secret masking); [[[default:anvil-docs/other-concepts/error-reporting]]](C:/dev/project-library-global/anvil-docs/other-concepts/error-reporting.md) (errors must not carry secrets).
- **Topics:** security.
