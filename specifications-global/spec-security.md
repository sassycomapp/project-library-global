---
title: "spec-security"
doc-id: "mb-d16f800e"
updated: "2026-12-16"
---
# Security Specification

**Location:** `C:\dev\project-library-global\specifications-global\spec-security.md`
**Vault System:** [[[default:shared-features/shared-f-002/specification|Vault System Specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) — the single authoritative Vault document.
**Scope:** Project-agnostic security patterns. A project's specific roles, regulatory
posture, and implementation details belong in that project's own canonical security document.

---

**The Vault System:** The two-level secrets model, enforcement/masking pattern, and Vault implementation are now the single authoritative document [[[default:shared-features/shared-f-002/specification|Vault System Specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md). This file does not duplicate that content — reference [[[default:shared-features/shared-f-002/specification|Vault System Specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) for all Vault-related patterns.

## 1. RBAC and Data Access

- Every server function operating on application data carries an RBAC decorator.
- Role enforcement is always server-side. Client-side navigation visibility is a UX convenience
  only.
- All Data Tables are set to "No access" for client code — all data access goes through server
  functions.

## 2. Rate Limiting

Enforce via a Data Table, not an in-memory counter, so limits survive server restarts and work
across a multi-server environment.

## 3. Shared Numeric Security Standards

| Standard | Value |
|---|---|
| Password minimum length | 8 characters |
| Password maximum length allowed | At least 64 characters |
| Password composition rules | None: no required mix of upper case, lower case, numbers or symbols |
| Breached passwords | Refused (Anvil's "Require secure passwords" setting) |
| Context words in passwords | Refused: the app's name, the business's name and the user's email; sign-up and password change run through a server function that checks them first |
| Second factor | Required for every account holder (Anvil's "Require 2-factor authentication", which applies to the whole app) |
| Owner's second factor | FIDO2 only (a hardware key or the device's passkey) |
| Vault second factor | In addition to sign-in, a code from the Owner's authenticator app (TOTP) on every open, with no remembered session ([[[default:shared-features/shared-f-002/specification\|The Vault System]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md)) |
| Lost second factor | Reset by the user through Anvil's "Allow 2-factor reset by email": a link valid for 10 minutes; the reset form asks for the password |
| Shoppers | Buy as guests, without an account, so they never need a second factor |
| Remember-me and remembered second factor | At most 7 days |
| Rate limit — unauthenticated | 10 requests/minute/IP |
| Rate limit — authenticated | 100 requests/minute/user |
| Session inactivity timeout | 30 minutes |
| Audit log retention | 2 years |

