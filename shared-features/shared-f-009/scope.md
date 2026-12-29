---
title: "shared-f-009-scope"
updated: "2026-12-28"
doc-id: "mb-14bca1f3"
type: feature
tags: ["security", "personal data and law", "access and roles"]
aliases: ["mb-14bca1f3"]
---
# shared-f-009 — Scope

## Purpose

Every Mybizz application keeps its data safe by design, takes no card data, reports its failures to Mybizz, and lets the client answer each person's data protection rights from inside the application. The platform's security rules are in `security-global` and `specifications-global`; f-009 is what each application runs to meet them.

## Parts

f-009 has no parts.

## Rules

### Server-side protection

1. Every server function checks the caller's role on the server, and no data table is open to browser code ([[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) section 1; f-001 rule 5).
2. Every server function and HTTP endpoint is rate limited by the limits of spec-security section 3. A feature that needs its own limit (sign-in f-001, the Vault f-002, registration f-003, Help f-007) counts it in the same `rate_limits` table. Expired counters are deleted every hour.
3. Card data never reaches an instance or Mgmt: cards are taken only on the payment provider's hosted page (f-032), so each application stays in PCI DSS SAQ A ([[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md), PCI DSS).
4. No log, error message or event holds a credential, key, token, card data, password, second-factor code, Vault content, email content, or personal data beyond row ids.
5. Background task failures and unhandled exceptions above the error threshold are pushed to Mgmt as events ([[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md)); Mgmt records each security incident and tells the client of a personal data breach without undue delay (`mb-5-mgmt` f-080).

### Data protection rights

6. In a client instance the client is the controller and Mybizz the processor; in Mgmt Mybizz is the controller (Baseline, Roles). The controller answers each request; the application provides the means.
7. An Owner records each request about a person's data (access, rectification, erasure, restriction, objection or portability) as a data request, with the date received. The application shows its deadline, one month from receipt, and lists open requests until each is closed. Where the law allows, the Owner extends the deadline by up to two further months, recording the reason, and the person is told within the first month (UK GDPR article 12(3)). A closed request is kept for the period the Baseline sets for data protection requests, then deleted by f-008's nightly run.
8. **Access and portability:** the application gathers the person's data from every registered table, and from the history each feature keeps in the client's bucket, into one file, JSON and CSV, in the client's bucket under `exports/` (f-008), downloadable by the Owner for 24 hours.
9. **Erasure:** each feature registers how its personal data is erased: deleted, made anonymous, or kept where the law requires it (transactions, invoices and acceptance records, for the periods of the Baseline) and deleted at the end of that period. A registration covers the history its feature keeps in the client's bucket as well as its table, so an email body moved to the bucket (f-018) is erased with its row. When the erasure is done, the request keeps no readable trace of the person: the email address is replaced by a keyed hash and the list of rows is emptied. A restore from a backup applies every erasure made since that copy again, matching restored rows by that hash (f-008).
10. **Restriction and objection:** a restricted person receives no marketing and no automatic message, and their records are left out of AI processing until the restriction is lifted. An objection to marketing is f-019's unsubscribe.
11. **Rectification** is done by editing the record in its own feature; the data request records it.
12. A Customer may ask for access or erasure from the customer portal (f-025); the request becomes a data request and the Owner is notified.
13. Access, erasure and lifting a restriction need a fresh second factor (f-001 rule 15).

## Limits

- Sign-in, sessions, roles and the audit trail are f-001's; the Vault is f-002's; consent and the legal documents are f-026's; retention of the bucket's history is f-008's.
- Security headers and the network in front of each instance belong to hosting (f-011).
- Mgmt has no customer portal; rule 12 applies where the product has one.

## Depends on

- f-001: roles, the fresh second factor and the audit trail.
- f-008: the bucket, exports and restores.
- f-012: the events to Mgmt.
- Every feature that holds personal data: its erasure registration.

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (role checks, closed tables and rate limits); [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (UK GDPR, PCI DSS and retention); [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md) (what reaches Mgmt).
- **Uses:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (roles, fresh second factor and audit trail); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (the bucket, exports and restores); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (the events to Mgmt); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md) (an objection to marketing is its unsubscribe); [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md) (requests from the customer portal); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (cards taken only on the provider's page); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md); [[[default:shared-features/shared-f-007/scope]]](C:/dev/project-library-global/shared-features/shared-f-007/scope.md); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md); [[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-009/tests]]](C:/dev/project-library-global/shared-features/shared-f-009/tests.md).
- **Topics:** security; personal data and law; access and roles.
