---
title: "shared-f-013-scope"
updated: "2026-12-28"
doc-id: "mb-dc6c6855"
type: feature
tags: ["payments", "business"]
aliases: ["mb-dc6c6855"]
---
# shared-f-013 — Scope

## Purpose

Every client pays one fixed price, in advance, through Paddle, which carries the tax worldwide; Mgmt follows every payment and every referral with no work by Mybizz. In its own app the Owner sees the plan, the next renewal and the referrals, and shares the referral kit.

## Parts

| Part | Name | What it covers |
|---|---|---|
| f-013.1 | Monthly plan, with the Plan and billing tab | Rules 1 to 7 and 14 |
| f-013.2 | Annual plan | Rules 8 and 9 |
| f-013.3 | Referrals and the referral kit | Rules 10 to 13 |

## Rules

### f-013.1 Monthly plan, with the Plan and billing tab

1. The prices, the plans each product offers and the terms are those of [[[default:adr-global/adr-tiers-model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md). Paddle sells every subscription as Merchant of Record ([[[default:shared-features/shared-f-013/decisions/adr-client-billing-merchant-of-record]]](C:/dev/project-library-global/shared-features/shared-f-013/decisions/adr-client-billing-merchant-of-record.md)), at a fixed price in each market's currency.
2. Paddle takes every payment and issues every tax invoice; the client changes its card, downloads its invoices and cancels through Paddle's customer portal. No instance calls Paddle, and no card detail reaches an instance or Mgmt.
3. Mgmt acts on every Paddle notification, and keeps each one as received, as the specification's section 1.3 sets out (`mb-5-mgmt` f-076).
4. A client that does not pay keeps full service for 7 days from the first failed payment, is suspended from day 7 and leaves on day 37; a payment at any time up to day 37 restores it at once. A chargeback counts as a failed payment (decision 41). The client's data is never withheld (decision 27).
5. While suspended for non-payment, the team sees the payment-needed page, and Owners keep Settings, Help and the data export. The public website and the customer portal keep working until day 30, with their emails to customers; from day 31 they show that the business is temporarily unavailable, with no mention of payment, and nothing more is sent to the client's customers. The nightly copy to the client's bucket and the heartbeat continue throughout (decision 27). A suspension for abuse or fair use closes the public website and the customer portal at once.
6. The Plan and billing tab of Settings, for Owners only, shows the plan, the next renewal and a mock-up of the next renewal invoice, written by Mgmt into `plan_summary` daily and after every change. Its amounts are Paddle's own display text ([[[default:shared-features/shared-f-013/decisions/adr-plan-summary-display-text]]](C:/dev/project-library-global/shared-features/shared-f-013/decisions/adr-plan-summary-display-text.md)).
7. An Owner changes the plan from the tab: monthly to annual at once, annual to monthly at the next renewal, and to or from the Enterprise plan on a product that offers it. A plan change needs a fresh second factor (f-001 rule 15). The Enterprise plan's start and end move the instance as f-011 rule 11 sets out.

### f-013.2 Annual plan

8. The annual plan, on platform applications only, bills 12 months for the price of 10, in advance.
9. Moving from monthly to annual is billed at once, with the unused part of the paid month credited by Paddle. A move from annual to monthly takes effect at the next renewal. A move to the monthly or Enterprise plan loses the client's referral credits (rule 12).

### f-013.3 Referrals and the referral kit

10. Every client on the annual plan of a platform application has a referral code and link. A new client registered with it is a pending referral, confirmed by its first annual payment.
11. Each confirmed referral takes one month's price off the referring client's next annual renewal, at most 5 a renewal; more stand in reserve and replace any lost to a refund. Mgmt applies them as one Paddle discount for that renewal (`mb-5-mgmt` f-076).
12. A credit is never paid in cash; a client that leaves or moves to the monthly or Enterprise plan loses its credits (decision 42).
13. An annual client's Owner shares the referral kit from the Plan and billing tab: the link, a ready-made post per social platform, an email banner, a website badge and a pop-up. The banner, badge and pop-up are off until the Owner switches them on, and every item says that the client gains a discount when someone joins.

### An instance with no subscription (f-013.1)

14. A `test` or `own` client of Mybizz (`mb-5-mgmt` f-070) has no subscription. Its Plan and billing tab says so and offers no plan change, payment link or referral kit, and Mgmt refuses a request for one. Everything else in the instance works as for every client.

## Limits

- Mybizz's own books, VAT and company filings are in [[[data-mybizz-mgt:business/mybizz-live/adr-company-compliance]]](C:/data-mybizz-mgt/business/mybizz-live/adr-company-compliance.md); the cash flow and cost per client are in each product's business plan.
- The payment gateway a client uses for its own customers is f-032.
- Mgmt's billing records, its Paddle handling and its `referrals` table are `mb-5-mgmt` f-076's.

## Depends on

- f-001: the Owner role and the fresh second factor.
- f-004: the Plan and billing tab and the referral kit's switches.
- f-011: the Enterprise move.
- f-012: `plan_summary` through the management endpoint, `account_state`, and instance requests to Mgmt.
- f-018, f-027, f-030: the email banner, the website badge and pop-up, and the share window.

## Links

- **Governs:** [[[default:adr-global/adr-tiers-model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md) (prices, plans and terms); [[[default:shared-features/shared-f-013/decisions/adr-client-billing-merchant-of-record]]](C:/dev/project-library-global/shared-features/shared-f-013/decisions/adr-client-billing-merchant-of-record.md) (Paddle sells every subscription); [[[default:shared-features/shared-f-013/decisions/adr-plan-summary-display-text]]](C:/dev/project-library-global/shared-features/shared-f-013/decisions/adr-plan-summary-display-text.md) (amounts are Paddle's text).
- **Uses:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (Owner role and fresh second factor); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (the Plan and billing tab and kit switches); [[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md) (the Enterprise move); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (plan_summary, account state and requests to Mgmt); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (the email banner); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) (website badge and pop-up); [[[default:shared-features/shared-f-030/scope]]](C:/dev/project-library-global/shared-features/shared-f-030/scope.md) (the share window); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (the client's own payment gateway).
- **Tested by:** [[[default:shared-features/shared-f-013/tests]]](C:/dev/project-library-global/shared-features/shared-f-013/tests.md).
- **Topics:** payments; business.
