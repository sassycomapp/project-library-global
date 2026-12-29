---
title: "pol-security-and-data-governance"
doc-id: "mb-e779e1b8"
updated: "2026-12-28"
type: policy
tags: ["security", "access and roles", "personal data and law"]
aliases: ["mb-e779e1b8"]
---
# Policy — Security and Data Governance

**Binding.** All development work on any Anvil.works project under this operation must
conform. No exceptions without documented justification.

---

## What

### Secrets Never Leave the Vault

Every credential is held as f-002 sets out: the client's keys in the Vault, platform
credentials in the instance's settings ([[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md)). Never stored in plain
columns, never hardcoded, never logged in plaintext.

### RBAC Is Mandatory, Not Optional

Every server function that isn't intentionally and documentedly public carries an
explicit auth decorator. A function with neither a decorator nor a documented reason for
being public is a Critical finding, full stop — not a style note, not a "get to it later"
item. The mechanical check: grep every server module for the decorator; any function
missing one is a finding.

### Data Belongs to the Client

A client's data is theirs. Each client has its own R2 storage. On offboarding, a full,
usable export of everything — Data Tables, encryption key, decrypted Vault contents — is
written to the client's R2 bucket, which is in the client's own Cloudflare account; Mybizz
then leaves that account and retains nothing of the client's data. See [[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover|Client R2 Storage and Exit Handover]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md). Each project library holds its offboarding procedure; this policy states the underlying principle it must never violate.

### Client-Facing Data Exposure

No server function returns more data to the client than that specific request needs.
Returning an entire row when only two fields are needed is a data-exposure risk, not just
an inefficiency — treat it accordingly.

### Enforcement Severity

Security issues are always Critical, per [[[default:policy-global/pol-anvil-first-development|Policy — Anvil-First Development]]](C:/dev/project-library-global/policy-global/pol-anvil-first-development.md)'s enforcement
table. RBAC violations, secret-handling errors, and over-broad client-facing data returns
are Critical without exception.

---

## Why

The operation's whole model depends on client trust — each client instance holds one
business's real operational and customer data. A security or data-governance failure in
one instance is a trust failure for the whole platform, not a contained incident. The
Vault-only rule exists because Anvil Secrets are set by Mybizz outside the application,
where clients have no access.
The RBAC mechanical check exists because a manual review misses what a function
accidentally left unprotected; a grep does not.

---

## Where

Every project this operation builds on Anvil.works. Applies to every server function,
every credential, every offboarding event, without exception.

## Links

- **Governs:** [[[default:policy-global/pol-anvil-first-development]]](C:/dev/project-library-global/policy-global/pol-anvil-first-development.md) (enforcement severity); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (security requirements).
- **Uses:** [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) (secrets in the Vault); [[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md) (the client's data and storage); [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (keeping tables from client code); [[[default:anvil-docs/server/_index]]](C:/dev/project-library-global/anvil-docs/server/_index.md) (server functions check the role).
- **Topics:** security; access and roles; personal data and law.
