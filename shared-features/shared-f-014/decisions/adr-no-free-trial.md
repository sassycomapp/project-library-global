---
title: "adr-no-free-trial"
doc-id: "mb-4d9be554"
updated: "2026-12-28"
type: feature
tags: ["business", "marketing"]
aliases: ["mb-4d9be554"]
---
# No Free Trial

**Status:** Accepted

---

## Context

A Mybizz application does nothing useful until it is configured: Vault, payment gateway, email domain, business profile and services. A trial instance would cost Mybizz a container and a database for a prospect who may never pay, and would show a half-configured product.

---

## Decision

**No Mybizz application offers a free trial or a money-back guarantee.** Prospects use one demo app per platform application instead: a complete sample business, in which the prospect sees the product working in every role. Mybizz-FDA is tried on Mybizz's own front desk. How the demo app works is in [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md).

- The demo app runs the current release, in demo mode: email goes only to the prospect who caused it, payments use the gateways' test mode, and the Vault and account settings are read-only.
- It is reset every night.
- It runs on Mybizz's own account; no client data is ever in it.

Every paying client receives its own client instance, with its own container and its own database, from the first day.

---

## Consequences

- ✅ The prospect sees the real product, fully working, before paying
- ✅ One provisioning process for every client; no trial-to-paid transition
- ✅ No account is paid for a prospect who does not buy
- ⚠️ Every application builds demo mode and the nightly reset
- ⚠️ Mybizz keeps the sample business of `demo-{product}.mybizz.live` (f-014 rule 2) current with each release

---

## Related Documents

| Document | Relationship |
|---|---|
| [[[default:adr-global/adr-tiers-model\|Tiers Model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md) | The price and the setup services |
| [[[default:specifications-global/spec-client-activation-runbook\|Client Instance Activation Runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md) | Provisioning process applies to all clients from day one |

## Links

- **Governs:** [[[default:adr-global/adr-tiers-model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md) (the plans and no money-back terms).
- **Uses:** [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md) (how the demo app works).
- **Topics:** business; marketing.
