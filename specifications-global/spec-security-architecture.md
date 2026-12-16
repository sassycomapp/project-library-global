---
title: "spec-security-architecture"
doc-id: "mb-9112b5a3"
updated: "2026-12-16"
---
# Mybizz — Security & Secrets Architecture

**Related ADRs:** [[[default:adr-global/adr-payment-security-boundary-vault|Payment Security Boundary Vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md) (Vault), [[[default:adr-global/adr-client-instance-architecture|Client Instance Architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md), [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility|Mybizz Management Visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md)

**Note:** Reusable security patterns (the two-level secrets model, secret enforcement/masking,
RBAC/data access pattern, rate limiting) live in [[[default:specifications-global/spec-security|Security Specification]]](C:/dev/project-library-global/specifications-global/spec-security.md). The
regulatory baseline (UK GDPR, the client's own privacy law, PCI DSS, standard retention periods) is Mybizz-wide — see
[[[default:specifications-global/spec-regulatory-compliance-baseline|Regulatory Compliance Baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md). This document contains the Mybizz-wide security architecture and token model that applies to every application.

---

## 1. RBAC — Roles

Five roles, per the standard RBAC pattern (see [[[default:specifications-global/spec-security|Security Specification]]](C:/dev/project-library-global/specifications-global/spec-security.md)). Every instance has one Owner and any number of team members in the other roles:

| Role | Access | Per instance |
|---|---|---|
| Owner | Full access including Vault, financial data, user management | 1 per instance |
| Manager | Operational management — bookings, customers, marketing, reporting. No Vault or financial config | Any number |
| Admin | Booking and customer management. No financial reporting, settings, or Vault | Any number |
| Staff | Own calendar and bookings only | Any number |
| Customer | Own bookings, invoices, account in the customer portal | Unlimited |

### Sign-in

- Every account holder signs in with a password and a second factor. Anvil can require a second factor only for the whole app, so every account holder has one, a Customer with a portal account included. Shoppers who only buy check out as guests, without an account.
- The Owner uses only FIDO2 (a hardware key or the device's passkey), which resists phishing. The Owner's high-value functions are refused while any other kind of second factor is enrolled.
- Vault access, refunds above the set limit, role changes, exports, gateway changes and price changes need a second factor given in the last five minutes. The user re-confirms by signing in again with password and second factor (for FIDO2, Anvil's `anvil.users.mfa.get_fido_mfa_login` and `anvil.users.login_with_email`); the server accepts these calls only within five minutes of the user's `last_login`. Vault access needs this on every open, and the Vault also asks for its own code from the Owner's authenticator app ([[[default:shared-features/shared-f-002/specification|The Vault System]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md)).

### Ending a user's sessions

A user who loses a second factor resets it through Anvil's "Allow 2-factor reset by email": the emailed link is valid for 10 minutes and the reset form asks for the password. The reset is written to the audit log.

The Owner can end any user's sessions. A server function clears that user's remembered logins and remembered second factor, and records the time; every server function refuses a session that began before that time.

## 2. mb-5-mgmt Token Security (per [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility|mb-5-mgmt Visibility and Control]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md) ADR)

mb-5-mgmt communicates with client instances via bidirectional HTTP endpoints secured
with per-client Bearer tokens. This is the standard Mybizz service-to-service authentication
pattern — there is no reusable pattern here beyond the general "use Bearer tokens for
service-to-service auth" idea, which isn't specific enough to be worth extracting.

### Token Types

| Direction | Token Type | Storage |
|---|---|---|
| Mybizz → Client | Per-client Bearer token (unique per instance) | mb-5-mgmt client registry (encrypted); client instance management config |
| Client → Mybizz | Shared event push token | Each client instance's Vault |

### Security Properties

- **Per-client isolation:** a unique management Bearer token per client instance — compromise of
  one instance does not affect others.
- **Encrypted storage:** management tokens stored encrypted in mb-5-mgmt's client
  registry.
- **Server-side validation:** all management endpoints validate the Bearer token before
  processing; invalid tokens receive HTTP 403.
- **Non-blocking event push:** client-to-Mybizz event push calls are non-blocking — failure to
  reach mb-5-mgmt does not block client instance processing.

### Token Lifecycle

- **Generation:** unique token generated at provisioning (see [[[default:specifications-global/spec-client-activation-runbook|Client Activation Runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md) in
  `specifications/`).
- **Storage:** stored in both the mb-5-mgmt registry (encrypted) and the client
  instance's own config.
- **Rotation:** not automated in V1 — manual rotation via re-provisioning if compromise is
  suspected.
- **Revocation:** delete from both the mb-5-mgmt registry and the client instance config.

## 3. Regulatory Compliance

The regulatory baseline (UK GDPR, the client's own privacy law, PCI DSS, standard retention periods) is Mybizz-wide — see
[[[default:specifications-global/spec-regulatory-compliance-baseline|Regulatory Compliance Baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md). The standard applicability:

- **PCI DSS applies** — Mybizz processes payments via Stripe, placing
  it in SAQ A scope per the Mybizz-wide standard.
- **GDPR applies conditionally** — if an app serves EU customers (determined by actual client
  base, not fixed at build time).
- No data categories beyond the Mybizz-wide retention defaults are tracked.

### Mybizz-Live Ltd's own security and cover

- **Cyber Essentials:** Mybizz-Live Ltd holds whole-organisation Cyber Essentials certification, renewed yearly. Every cloud service Mybizz uses requires a hardware security key (FIDO2) for sign-in, and AWS's root user is kept unused ([[[default:security-global/compliance/sec-cyber-essentials-compliance]]](C:/dev/project-library-global/security-global/compliance/sec-cyber-essentials-compliance.md)).
- **Insurance:** technology professional indemnity, cyber liability and public liability under one policy; each policy condition is met by a safeguard and checked by a test ([[[default:adr-global/adr-business-insurance]]](C:/dev/project-library-global/adr-global/adr-business-insurance.md)).
- **Incidents:** every business's incident response plan records each incident in Mgmt, calls the insurer's incident line before engaging any outside supplier, reports a personal data breach to the Information Commissioner's Office within 72 hours, and notifies affected clients without undue delay.
- **Company obligations:** [[[default:adr-global/adr-company-compliance]]](C:/dev/project-library-global/adr-global/adr-company-compliance.md).


## 4. Data Protection Levels

Every kind of data an application holds is given one protection level. The level decides who may see it, where it is kept and how it is handled. An application's data inventory names, for every kind of data, its owner, its readers, its writers, its protection level and its retention.

| Level | What it covers | Who may read it | How it is kept and handled |
|---|---|---|---|
| Public | Data meant for anyone: the catalogue, public prices, published pages | Anyone, signed in or not | No restriction beyond server authority over every change |
| Internal | The client's business data that is not about a person: stock, services, schedules, settings | Signed-in roles the access matrix names | Served only by server functions; tables give client code no access |
| Personal | Personal data under the UK GDPR: names, contact details, addresses, order and booking history of customers and staff | The person it is about, and the roles the access matrix names, limited to their own rows where the role is row-scoped | As Internal, plus: exported and deleted on the person's request; every export is recorded in the audit log; never written to logs in clear |
| Restricted | Special category data under the UK GDPR, credentials and keys, payment tokens, management tokens, and anything whose leak causes direct financial loss | The Owner, or the server alone | As Personal, plus: credentials and keys only in the Vault; payment card details never held (only the gateway's token); every read recorded in the audit log; a fresh second factor for any person who reads it |

A kind of data that fits two levels takes the higher. Retention follows the defaults of [[[default:specifications-global/spec-regulatory-compliance-baseline|Regulatory Compliance Baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md); a kind of data it does not list gets its own retention, with the reason, in the application's data inventory.
