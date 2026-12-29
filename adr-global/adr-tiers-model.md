---
title: "adr-tiers-model"
doc-id: "mb-beb7c182"
updated: "2026-12-28"
type: decision
tags: ["business", "payments", "hosting"]
aliases: ["mb-beb7c182"]
---
# Tiers Model
Status: Accepted

---

## Context

Every Mybizz application sells a subscription to its clients. The suite has two kinds of application: platform applications (Mybizz-Subs, Mybizz-CS and Mybizz-Ecom), each a full business system, and AI solutions (Mybizz Front Desk Assistant, Mybizz-FDA), each a single focused service. Clients can also buy help with setup. The two must not be confused: one is the price of the product, the other is a one-off service.

Competitors sell in tiers, charge for extra staff and add-ons, and lock clients into contracts. Mybizz sells one offer that holds everything. The monthly plan matches the terms of Mybizz's hosting suppliers, Hetzner and Ubicloud: billing by use, no contract and no lock-in. The annual plan rewards a client who commits for a year with two months free, and gives Mybizz a year's revenue up front.

---

## Decision

**Every Mybizz application has one price for its kind, with no tiers:**

| Kind | Applications | Price |
|---|---|---|
| Platform application | Mybizz-Subs, Mybizz-CS, Mybizz-Ecom | £119 a month, or £1,190 a year on the annual plan |
| AI solution | Mybizz-FDA | £45 a month; no annual plan |
| Enterprise hosting plan | Any platform application | £299 a month, or £2,990 a year |

Prices are charged in the client's own currency at the fixed price for that currency. The rules below apply to every application unless a row names one kind.

| Item | Rule |
|---|---|
| Price | The price of the application's kind, before tax; charged at the fixed price for the client's currency (below) |
| Annual plan | Platform applications and Enterprise only: 12 months for the price of 10, paid up front |
| Term | Monthly plan: month to month, with no contract and no minimum period. Annual plan: one year, renewed each year |
| Billing | Monthly or yearly, in advance, through Paddle as Merchant of Record ([[[default:shared-features/shared-f-013/specification\|Client Billing]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md)) |
| Cancellation | At any time, effective at the end of the paid month or the paid year; no refund for part of a month or a year |
| Features | Every feature of the application; no tiers |
| Staff | Unlimited staff logins |
| Add-ons | None; nothing is sold on top of the subscription |
| Hosting | Each client instance on its own container and its own database, on a shared application server, included in the price; Enterprise on a dedicated server (below) ([[[default:specifications-global/spec-client-instance-hosting\|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md)) |
| Trial | None; prospects use the demo apps ([[[default:shared-features/shared-f-014/decisions/adr-no-free-trial\|No Free Trial]]](C:/dev/project-library-global/shared-features/shared-f-014/decisions/adr-no-free-trial.md)); Mybizz-FDA has no demo app, and a prospect tries it on Mybizz's own front desk (f-014.2) |

### Price

Mybizz prices are stated in pounds sterling (GBP), before tax; each other market currency has its own fixed price in Paddle (Client Billing section 1.1). The annual price is 10 times the monthly price: pay for 10 months, get 2 months free.

### Setup services

- **Self-setup** with the onboarding wizard and help videos: included.
- **Assisted setup:** one month's subscription of the application, once. Mybizz sets up the instance with the client. Mybizz-FDA sells no assisted setup.
- Setup services are separate from the subscription and never change its price or features.

### Referral credit

- Only platform applications take part; AI solutions and Enterprise do not.
- Only the annual plan takes part: the referring client and the referred client are both on the annual plan.
- An annual client that refers a new client earns one credit when the new client's first annual payment completes. Until then the referral is pending.
- Each credit takes one month's price off the referring client's next annual renewal, at most 5 credits per renewal. The referring client then still pays more than its yearly cost to Mybizz: the container, usage and a share of the database, about £293 a year.
- Credits beyond 5 stand in reserve, replace any credit lost to a refund, and carry forward to the next renewal.
- A credit is never paid out in cash. A client that leaves, or moves to the monthly or Enterprise plan, loses its credits.
- A referred client gets the same offer: on the annual plan it has its own referral code and earns its own credits.
- Mybizz gives each annual client a referral kit to share: its referral link, ready-made social posts, an email banner, and an optional badge and pop-up for its own website. Every kit item says that the client gains a discount when someone joins.
- How credits are recorded, applied and shown is in [[[default:shared-features/shared-f-013/specification|Client Billing]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md) section 1.5.

### Enterprise

- **What it is.** A platform application client that is large all year (a very large catalogue or membership base, heavy daily traffic, high transaction volumes) runs on a dedicated Hetzner `CCX33` application server of the client's own: 8 processors reserved for the one client and 32 GB of memory.
- **What it includes.** The client's container at 8 GiB of memory, with the database connections of [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) for Enterprise; a private test copy of the instance on the same server, holding the client's settings and catalogue and no customer data; every feature and every release on the same day as every other client instance, built from the same release image, with no custom features.
- **Price.** £299 a month, or £2,990 a year. The dedicated server costs Mybizz about £139 a month with backups ([[[default:specifications-global/spec-client-instance-hosting|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) section 11). £299 leaves a margin of about £160 a month, against about £113 for a standard client, and the higher margin pays for the extra server set-up and care. A fixed price needs no negotiation; no custom features keeps one template for every client.
- **When.** A dedicated server is a long-term decision for a client that is permanently large. A short spike, such as a flash sale, is met by Mgmt raising the container's memory on the shared server.
- **Not for AI solutions.** An AI solution's load is small and fixed by design.

### Architectural rules

1. The application holds no tier logic, feature limits or staff limits.
2. The client registry in mb-5-mgmt records the application, the subscription status, the plan (monthly, annual or Enterprise), whether assisted setup was bought, and which client referred the client; mb-5-mgmt's `referrals` table records every referral and its state.
3. A price change is a business decision recorded here; it needs no code change.

---

## Consequences

### Positive
- One offer per kind of application to explain, sell and support
- No tier, feature-limit or upgrade code to build or test
- No lock-in: the client stays because the product is worth it

### Negative
- Each client's container and database put a hosting cost on Mybizz from the first day
- The price must cover that hosting cost for every client; break-even is 9 clients ([[[default:shared-features/shared-f-013/specification|Client Billing]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md))
- An annual plan earns 10 months' revenue for 12 months of hosting

### Neutral
- No effect on the technical architecture beyond the client registry

---

## Related Documents

- [[[default:shared-features/shared-f-003/specification|Onboarding System — Engineering Plan]]](C:/dev/project-library-global/shared-features/shared-f-003/specification.md) — Onboarding flow
- [[[default:shared-features/shared-f-014/decisions/adr-no-free-trial|No Free Trial]]](C:/dev/project-library-global/shared-features/shared-f-014/decisions/adr-no-free-trial.md) — The demo apps
- [[[default:shared-features/shared-f-013/specification|Client Billing]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md) — How the subscription is billed and collected

## Links

- **Governs:** [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (Enterprise allowances).
- **Uses:** [[[default:shared-features/shared-f-013/specification]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md) (billing, collection and referral credit); [[[default:shared-features/shared-f-003/specification]]](C:/dev/project-library-global/shared-features/shared-f-003/specification.md) (onboarding); [[[default:shared-features/shared-f-014/decisions/adr-no-free-trial]]](C:/dev/project-library-global/shared-features/shared-f-014/decisions/adr-no-free-trial.md) (the demo apps); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (Enterprise server).
- **Topics:** business; payments; hosting.
