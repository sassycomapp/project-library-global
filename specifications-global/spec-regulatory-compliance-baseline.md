---
title: "spec-regulatory-compliance-baseline"
doc-id: "mb-6f1553b6"
updated: "2026-12-28"
type: specification
tags: ["personal data and law", "security"]
aliases: ["mb-6f1553b6"]
---
# Mybizz — Regulatory Compliance Baseline (Specification)

**Scope:** Mybizz-wide. This posture applies because Mybizz-Live Ltd is a United Kingdom company, operated from the United Kingdom, that serves businesses in the United States, Canada, the United Kingdom and the European Union, and runs one app and one database per client, never a multi-tenant model. It does not depend on what any individual app does.
App-specific facts (e.g., whether a given app actually processes payments, and therefore whether
PCI DSS applies to it) are recorded in [[[default:specifications-global/spec-security-architecture|Security Architecture Specification]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md), which
should reference this baseline rather than restate it.

---

## Roles

- **Each client is the controller** of the personal data of its own customers and staff. Mybizz-Live Ltd processes that data on the client's behalf, as **processor**, under the data processing agreement each client accepts.
- **Mybizz-Live Ltd is the controller** of its own records of client businesses: their contacts, registry record and billing status in Mgmt.
- All work with access to client personal data is carried out from the United Kingdom or from within the markets Mybizz serves, so that no other country's data protection law reaches Mybizz's processing.

## UK GDPR — Mandatory, Every App

Mybizz-Live Ltd is subject to the UK GDPR and the Data Protection Act 2018. Mybizz-Live Ltd registers with the Information Commissioner's Office (ICO) and pays its data protection fee before launch. The data subject rights — access, rectification, erasure, restriction, objection and portability — are implemented in every app.

## The Client's Own Law — Per Client

Each client's own law governs the data the client controls:

| Client's market | Law |
|---|---|
| United Kingdom | UK GDPR and the Data Protection Act 2018 |
| European Union | EU GDPR |
| Canada | PIPEDA; in Quebec, Law 25 |
| United States | The privacy law of the client's state, such as the California Consumer Privacy Act (CCPA) |

The data-subject-rights implementation required by the UK GDPR (export and anonymisation functions) satisfies every law in the table: no separate implementation is needed per law. Each client's legal pages are written for the client's own law in the Clause Builder.

The application servers and the database service that hold client data are in Germany, inside the European Union. Data of clients in the United Kingdom may be held there under the United Kingdom's adequacy regulations for the European Economic Area.

## Personal Data Breaches

Mybizz, as processor, tells the affected client of a personal data breach without undue delay. The controller notifies its supervisory authority within 72 hours where its law requires it, and the people affected where the breach puts them at high risk. Mybizz's own procedure is in each app's incident response plan.

## PCI DSS — Conditional, Per App

Applies to any app that processes payments. The standard Mybizz approach: store only payment
tokens, never raw card numbers — this places a compliant app in SAQ A, the lowest compliance
scope. An annual Self-Assessment Questionnaire is required for any app in scope.

SAQ A also requires that the payment page cannot be tampered with by scripts: card details are taken only in Stripe Checkout (its hosted page or its embedded form), never in the app's own inputs; every script on a page that hosts or redirects to payment is listed and approved, and the list is checked at every release (test SC-10).

## Standard Data Retention Periods (Mybizz-Wide Defaults)

| Data Type | Retention |
|---|---|
| Contacts | Indefinite, unless deletion requested |
| Transactions, invoices and credit notes | 10 years in every country, meeting the longest requirement among the suite's markets (France, Italy); decision 34 |
| Financial audit log and exchange rates | Never deleted while the instance exists |
| Audit logs | 2 years |
| Security incident records in Mgmt, once closed | 6 years (`mb-5-mgmt` f-080) |
| Cookie consent records | 2 years |
| Acceptance records of the Terms and Conditions and the Privacy Policy | 7 years |
| Email logs | 90 days |
| Completed tasks | Auto-deleted after 90 days |
| Data protection requests, once closed | 2 years (f-009) |
| Accepted quotes | 10 years (contract and tax records, f-017); decision 34 |
| Client registry, amendment log, referrals and billing record in Mgmt, after exit | 10 years (f-070); decision 34 |

A given app may need additional data categories beyond this list (recorded in that app's own
security document) but should not override these defaults without a stated reason.

## The Client's Policies

Each client writes its own Privacy Policy, Terms and Conditions and, where its product has the cookie banner, Cookie Policy in the Clause Builder, from Mybizz's suggested clauses. The policies are optional and the client is responsible for them, under its recorded acknowledgement. Their versions, the acceptance of the Terms and Conditions and the Privacy Policy, the cookie banner and every consent record follow [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) and [[[default:shared-features/shared-f-026/specification]]](C:/dev/project-library-global/shared-features/shared-f-026/specification.md).

## Standard Offboarding Data Handover Procedure

On client offboarding, all the client's data is written to the client's own R2 bucket, and the client leaves in possession of that bucket. After the client confirms the handover, or 14 days after the checked export (decision 39), the platform retains nothing of the client's data except the records Mybizz is legally required to keep. [[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover|Client R2 Storage and Exit Handover]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md).

**Handover package, written to the client's R2 bucket:**
1. Full export of all Data Tables belonging to that client instance
2. The client's `encryption_key`
3. All Vault contents in decrypted form
4. Everything the bucket already holds (webhook payloads, logs, backups)

**Handover:** the bucket sits in the client's own Cloudflare account; Mybizz's Cloudflare user leaves that account.

**Post-handover:**
- All client data is removed from the platform
- No backup copies are retained beyond standard backup rotation window
- Offboarding is logged with timestamp, its cause or the Mybizz user who did it, and confirmation of data removal

**Legal basis:** Article 20 of the UK GDPR and of the EU GDPR (right to data portability). The procedure ensures clients can take their data to another
provider without platform lock-in.

## Links

- **Uses:** [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) (which apps each duty applies to); [[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md) (offboarding handover); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (the client's policies); [[[default:shared-features/shared-f-026/specification]]](C:/dev/project-library-global/shared-features/shared-f-026/specification.md) (legal documents); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (data requests and retention).
- **Topics:** personal data and law; security.
