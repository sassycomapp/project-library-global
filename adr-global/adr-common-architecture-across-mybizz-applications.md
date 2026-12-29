---
title: "adr-common-architecture-across-mybizz-applications"
updated: "2026-12-28"
doc-id: "mb-035ff93b"
type: decision
tags: ["PDLF", "documents"]
aliases: ["mb-035ff93b"]
---
# `common-architecture-across-mybizz-applications` ADR — Mybizz Applications Share Everything They Can

**Status:** Accepted
**Applies to:** Every Mybizz application: `mb-1-fda`, `mb-2-subs`, `mb-3-cs`, `mb-4-ecom` and every later one

---

## Context

Mybizz builds four applications, each separate and sharing nothing with another at runtime: `mb-1-fda`, Mybizz Front Desk Assistant, an AI front desk; `mb-2-subs`, Mybizz-Subs, for membership and subscription businesses; `mb-3-cs`, Mybizz-CS, for consulting and services businesses; and `mb-4-ecom`, Mybizz-Ecom, for e-commerce businesses. They differ in their business domain: `mb-1-fda` centres on conversations and enquiries, `mb-2-subs` on memberships and recurring billing, `mb-3-cs` on scheduling and bookings, `mb-4-ecom` on catalogue, cart and orders. Underneath, they need the same things: the five-app structure, client isolation, secrets, payments, webhooks, email, storage, management and compliance.

Built separately, the same need would be solved differently in each application. Each difference doubles maintenance, stops lessons from carrying over, and makes PDLF's steps branch by application.

---

## Decision

1. **Whatever can be common between Mybizz applications is kept common.** Each common aspect is defined once, in `project-library-global`, and implemented the same way in every application.
2. **The common features are numbered in the suite feature register** (`docs-platform/project-suite-scope/mybizz-feature-register.md`), with one design each and one authoritative schema from which each application selects its tables and columns. **The common aspects are listed in** [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications|Common Aspects for Mybizz Anvil Applications]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md).
3. **An application deviates from a common aspect only where its business domain requires it.** The deviation and its reason are recorded as an ADR in that application's project library.
4. **The rule works in both directions.** An improvement to a common aspect made while building one application is written back to `project-library-global` and applied to every other application in its next release. No application is the master of another.
5. **A project library holds only what is particular to its application.** Anything it holds that is common moves to `project-library-global`.

---

## Why

- **One method.** PDLF builds every application the same way, and its steps do not branch by application.
- **One maintenance.** A common aspect fixed once is fixed for every application.
- **Lessons carry over.** What one application teaches improves the others.
- **Minimal deviation.** Every difference between applications is deliberate and recorded, never accidental.

---

## Consequences

- Every application's plan, and its built code, are checked against the common aspects.
- A lesson about a common aspect is written to `project-library-global`.
- Content in `project-library-global` that is particular to one application moves to that application's project library.

## Links

- **Governs:** [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md) (the common aspects).
- **Uses:** [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md) (the numbered common features); [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (the one schema applications select from).
- **Topics:** PDLF; documents.
