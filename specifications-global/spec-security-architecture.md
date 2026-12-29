---
title: "spec-security-architecture"
doc-id: "mb-9112b5a3"
updated: "2026-12-28"
type: specification
tags: ["security", "access and roles"]
aliases: ["mb-9112b5a3"]
---
# Mybizz — Security & Secrets Architecture

**Related ADRs:** [[[default:adr-global/adr-payment-security-boundary-vault|Payment Security Boundary Vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md) (Vault), [[[default:adr-global/adr-client-instance-architecture|Client Instance Architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md), [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility|Mybizz Management Visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md)

**Note:** Reusable security patterns (the two-level secrets model, secret enforcement/masking,
RBAC/data access pattern, rate limiting) live in [[[default:specifications-global/spec-security|Security Specification]]](C:/dev/project-library-global/specifications-global/spec-security.md). The
regulatory baseline (UK GDPR, the client's own privacy law, PCI DSS, standard retention periods) is Mybizz-wide — see
[[[default:specifications-global/spec-regulatory-compliance-baseline|Regulatory Compliance Baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md). This document contains the Mybizz-wide security architecture and token model that applies to every application.

---

## 1. Roles and sign-in

The roles, sign-in, second factors, sessions and audit trail of every application are f-001, in [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md).

## 2. mb-5-mgmt Token Security (per [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility|mb-5-mgmt Visibility and Control]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md) ADR)

mb-5-mgmt communicates with client instances via bidirectional HTTP endpoints secured
with per-client Bearer tokens. This is the standard Mybizz service-to-service authentication
pattern — there is no reusable pattern here beyond the general "use Bearer tokens for
service-to-service auth" idea, which isn't specific enough to be worth extracting.

### Token Types

| Direction | Token Type | Storage |
|---|---|---|
| Mybizz → Client | Per-client Bearer token (unique per instance) | Mgmt's Vault; the client's settings file ([[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) section 1.1) |
| Client → Mybizz | Per-client event push token | Its SHA-256 hash in Mgmt; the token in the client's settings file ([[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) section 1.1) |

### Security Properties

- **Per-client isolation:** a unique management Bearer token per client instance — compromise of
  one instance does not affect others.
- **Encrypted storage:** management tokens stored encrypted in Mgmt's Vault; the
  client registry holds none.
- **Server-side validation:** all management endpoints validate the Bearer token before
  processing; invalid tokens receive HTTP 401.
- **Non-blocking event push:** client-to-Mybizz event push calls are non-blocking — failure to
  reach mb-5-mgmt does not block client instance processing.

### Token Lifecycle

- **Generation:** unique token generated at provisioning (see [[[default:specifications-global/spec-client-activation-runbook|Client Activation Runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md) in
  `specifications-global/`).
- **Storage and rotation:** f-002 rules 2 and 18 ([[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md)).
- **Revocation:** delete from Mgmt's Vault and the client's settings file.

## 3. Regulatory Compliance

The regulatory baseline (UK GDPR, the client's own privacy law, PCI DSS, standard retention periods) is Mybizz-wide — see
[[[default:specifications-global/spec-regulatory-compliance-baseline|Regulatory Compliance Baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md). The standard applicability:

- **PCI DSS applies** to an app that takes card payments through the client's own Stripe
  account, in SAQ A scope; Mybizz-FDA takes none.
- **UK GDPR applies to every app**; the client's own privacy law, the EU GDPR included, applies
  as the Baseline sets out.
- No data categories beyond the Mybizz-wide retention defaults are tracked.

### Mybizz-Live Ltd's own security and cover

- **Cyber Essentials:** Mybizz-Live Ltd obtains whole-organisation Cyber Essentials certification from its first client income and renews it yearly, and meets its five controls from the start. Every cloud service Mybizz uses requires a hardware security key (FIDO2) for sign-in, and AWS's root user is kept unused ([[[default:security-global/compliance/sec-cyber-essentials-compliance]]](C:/dev/project-library-global/security-global/compliance/sec-cyber-essentials-compliance.md)).
- **Insurance:** technology professional indemnity, cyber liability and public liability under one policy; each policy condition is met by a safeguard and checked by a test ([[[data-mybizz-mgt:business/mybizz-live/adr-business-insurance]]](C:/data-mybizz-mgt/business/mybizz-live/adr-business-insurance.md)).
- **Incidents:** every business's incident response plan records each incident in Mgmt, calls the insurer's incident line before engaging any outside supplier, reports a personal data breach to the Information Commissioner's Office within 72 hours, and notifies affected clients without undue delay.
- **Company obligations:** [[[data-mybizz-mgt:business/mybizz-live/adr-company-compliance]]](C:/data-mybizz-mgt/business/mybizz-live/adr-company-compliance.md).


## 4. Data Protection Levels

Every kind of data an application holds is given one protection level. The level decides who may see it, where it is kept and how it is handled. An application's data inventory names, for every kind of data, its owner, its readers, its writers, its protection level and its retention.

| Level | What it covers | Who may read it | How it is kept and handled |
|---|---|---|---|
| Public | Data meant for anyone: the catalogue, public prices, published pages | Anyone, signed in or not | No restriction beyond server authority over every change |
| Internal | The client's business data that is not about a person: stock, services, schedules, settings | Signed-in roles the access matrix names | Served only by server functions; tables give client code no access |
| Personal | Personal data under the UK GDPR: names, contact details, addresses, order and booking history of customers and staff; health details a customer mentions in an enquiry or booking | The person it is about, and the roles the access matrix names, limited to their own rows where the role is row-scoped | As Internal, plus: exported and deleted on the person's request; every export is recorded in the audit log; never written to logs in clear |
| Restricted | Special category data under the UK GDPR (other than health details a customer mentions in an enquiry or booking), credentials and keys, payment tokens, management tokens, and anything whose leak causes direct financial loss | The Owner, or the server alone | As Personal, plus: the client's credentials and keys only in the Vault, platform credentials only in the instance's settings file (f-002 rule 2); payment card details never held (only the gateway's token); every read recorded in the audit log; a fresh second factor for any person who reads it |

A kind of data that fits two levels takes the higher. Retention follows the defaults of [[[default:specifications-global/spec-regulatory-compliance-baseline|Regulatory Compliance Baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md); a kind of data it does not list gets its own retention, with the reason, in the application's data inventory.

## Links

- **Governs:** [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (regulatory duties); [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md) (keys in the Vault); [[[default:adr-global/adr-client-instance-architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md) (isolation).
- **Uses:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (roles and sign-in); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) (the Vault); [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md) (management tokens); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (reusable security patterns); [[[default:specifications-global/spec-client-activation-runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md) (generating tokens); [[[default:security-global/compliance/sec-cyber-essentials-compliance]]](C:/dev/project-library-global/security-global/compliance/sec-cyber-essentials-compliance.md) (Mybizz's own security); [[[default:anvil-docs/users/two-factor-authentication]]](C:/dev/project-library-global/anvil-docs/users/two-factor-authentication.md) (second factor).
- **Topics:** security; access and roles.
