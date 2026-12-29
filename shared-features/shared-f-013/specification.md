---
title: "shared-f-013-specification"
updated: "2026-12-28"
doc-id: "mb-bc4cc414"
type: feature
tags: ["payments", "business", "outside services"]
aliases: ["mb-bc4cc414"]
---
# shared-f-013 — Specification

Rule numbers are those of `scope.md`. The prices and terms are in [[[default:adr-global/adr-tiers-model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md); this specification does not repeat them.

## 1. Behaviour

### 1.1 Prices in Paddle

- Each plan of each product is one Paddle price: monthly, annual, Enterprise monthly and Enterprise annual, as the tiers model offers them. Assisted setup is a separate one-off Paddle price of one month's price, for every product except Mybizz-FDA, which sells none.
- Mybizz's reference currency is the pound sterling (GBP); Mybizz's prices, revenue, margins and books are stated in GBP. Supplier costs billed in US dollars or euros are converted at Mybizz's planning rates of **$1 = £0.745** and **€1 = £0.834**, the only exchange rates used in Mybizz's documents. Paddle pays Mybizz out in GBP.
- A client pays a fixed price in its market's currency: GBP in the United Kingdom, USD in the United States, CAD in Canada, EUR in the European Union. Each Paddle price is set in GBP, with one price override per other market currency: the price's `unit_price_overrides`, each a list of `country_codes` and a `unit_price` (`amount`, `currency_code`). Paddle shows a customer the override for its country before any automatic conversion ([Paddle: localized pricing](https://developer.paddle.com/build/products/offer-localized-pricing)).
- Mybizz's public pricing page shows each visitor the price for its country with Paddle.js `Paddle.PricePreview()`, which runs in the browser and needs no server ([Paddle: PricePreview](https://developer.paddle.com/paddlejs/methods/paddle-pricepreview)).
- Paddle's sandbox confirms, before launch, that the checkout charges each override's exact amount and that the overrides and the pricing-page script cost nothing beyond Paddle's fee; Paddle's documentation does not state either. It also confirms the exact call of 1.4 step 3, so that after a change from annual to monthly the next charge is the monthly price, on the renewal date.

### 1.2 How a client pays

1. Registration accepts only businesses based in Mybizz's markets (the United States, Canada, the United Kingdom and the European Union), and Paddle's checkout is limited to the same countries.
2. At registration (f-003) the client chooses its plan, and assisted setup if the product sells it and the client wants it, and pays the first month or year in Paddle's checkout. A referred client registers through the referring client's link or enters its code (1.5). The checkout collects the billing country and postal code, and optionally the business name and a VAT or tax number, which Paddle validates.
3. Paddle adds the tax due in the client's country; a client with a valid business tax number pays no VAT where the reverse charge applies.
4. Paddle renews the subscription in advance on the same day each month or year and emails the client its tax invoice for each payment.
5. Paddle pays Mybizz once a month, in GBP: the subscriptions collected, less Paddle's fee (5% + about £0.37 per payment) and the tax, with Paddle's statement of every payment.

### 1.3 Paddle's notifications to Mgmt

Mgmt receives every Paddle notification at `/_/api/paddle`, checks its `Paddle-Signature` header against Paddle's notification secret (held in Mgmt's Vault), rejects and logs one that fails, and stores every accepted one as received in Mybizz's own R2 bucket, in `paddle/YYYY-MM/`, before answering and acting. Mybizz's bucket is in Mybizz's own Cloudflare account and is used only by Mgmt.

| Paddle notification | What Mgmt does |
|---|---|
| `subscription.activated` | Records the client's Paddle customer and subscription in the client registry in state `provisioning` (`mb-5-mgmt` f-070) and starts provisioning (f-071) ([[[default:specifications-global/spec-client-activation-runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md)) |
| `subscription.updated` | Records the new plan. A move to an Enterprise price starts Move to Enterprise at the time the Owner chose; a move away from it starts Move to shared at the end of the paid period ([[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) section 12) |
| `transaction.completed` | Records the payment and `paid_until`. A payment suspension is lifted (1.6). A referred client's first annual payment confirms its referral; a renewal carrying referral credits marks them used (1.5) |
| `adjustment.created`, `adjustment.updated` | An approved refund or chargeback of a referred client's first annual payment returns its referral to pending (1.5), and a chargeback's reversal confirms it again; an approved chargeback also counts as a failed payment, and its reversal clears it (1.6) |
| `transaction.payment_failed` | Records `payment_failed_at`, the date of the first failed payment, if not already set |
| `subscription.past_due` | Recorded only; 1.6 runs from `payment_failed_at` |
| `subscription.canceled` | A cancellation by the client takes effect at the end of the paid period and starts the exit (`mb-5-mgmt` f-071); one after unpaid renewals leaves 1.6 to continue |

After every change, Mgmt writes the `plan_summary` row through the management endpoint (f-012 `plan_summary`), and does so daily as well.

### 1.4 Changing the plan

1. The Owner picks the new plan on the tab; `change_plan` checks the fresh second factor and sends the instance request `change_plan` to Mgmt (f-012). Where the product has no other plan, the tab shows no button and `change_plan` answers `plan_not_offered`.
2. Monthly to annual, and to Enterprise (except Enterprise annual to Enterprise monthly): Mgmt changes the Paddle subscription's price at once, Paddle crediting the unused part of the paid period (`proration_billing_mode` `prorated_immediately`); the Enterprise move follows at a time the Owner chooses on the tab.
3. Every other change, such as annual to monthly or away from Enterprise: Paddle has no scheduled price change (its `scheduled_change` covers only pause, cancel and resume), so Mgmt keeps the request and changes the subscription's price itself when the paid period ends, before Paddle bills the renewal.
4. The tab shows the change as requested (`requested_change`) until Paddle's `subscription.updated` reaches Mgmt and Mgmt writes the new `plan_summary`.

### 1.5 Referral credits

- **Codes and links.** Mgmt gives every annual client of a platform application a referral code and the link `https://mybizz.live/r/{code}`, which opens Mybizz's registration with the code filled in. A code is accepted only while its client is on the annual plan. The registration form tells a new client that the referring client will see its business name and whether it has subscribed.
- **States**, one row per referral in Mgmt's `referrals` table: `pending` (registered with the code, no annual payment yet), `confirmed` (first annual payment completed: one credit), `used` (taken off a renewal), `void` (the referred client left while pending, or the referring client left or moved to the monthly or Enterprise plan before the credit was used). A refund or chargeback of the first annual payment returns a referral to `pending`, and a chargeback's reversal confirms it again; a referred client that moves from monthly to annual confirms it at its first annual payment.
- **At renewal:** at most 5 credits; confirmed credits beyond 5 stand in reserve, replace a credit a refund returns to pending, and carry forward.
- **The discount in Paddle.** After every change to a client's confirmed credits, Mgmt sets one flat discount on the referring client's Paddle subscription, in its currency, for the next billing period only: the credits to be used times the monthly price. When the renewal completes, Mgmt marks them `used`.

### 1.6 A client that does not pay

Mgmt counts the days from `payment_failed_at`; Paddle's payment recovery retries the payment and emails the client throughout.

| Day | What happens |
|---|---|
| 0 | A renewal payment fails. Full service continues |
| 7 | Mgmt calls `suspend` (f-012) with reason `payment` and `public` `open`: the team sees only the payment-needed page; the public website, customer portal and their emails to customers keep working |
| 31 | Mgmt calls `suspend` with reason `payment` and `public` `closed`: the public website and customer portal show "temporarily unavailable", with no mention of payment; no automatic email, reminder or campaign goes to the client's customers; incoming payment webhooks are still recorded |
| Any day up to 37 | A completed payment clears `payment_failed_at`; Mgmt calls `unsuspend` and the client is back at once |
| 37 | Mgmt cancels the Paddle subscription if Paddle has not, and starts the client exit (`mb-5-mgmt` f-071) |

- The nightly copy to the client's bucket (f-008) and the heartbeat (f-012) run throughout, so the client's data is never withheld.
- A chargeback counts as a failed payment from the day Paddle reports it (decision 41): the same days run, and "Manage payment" opens a Paddle checkout for the amount.
- Billing is in advance, so no unpaid balance is carried forward; the most Mybizz can lose on one client is the hosting of those 37 days, about £7.

### 1.7 The Plan and billing tab

1. Shows the plan, the next renewal date and, on the annual plan, the mock-up of the next renewal from `plan_summary`: the lines and total exactly as stored (Paddle's display text, before tax); below the total, each pending referral by business name, the confirmed referrals in reserve, and the referral link.
2. Before a change that loses referral credits is confirmed, the tab says how many are lost.
3. On the monthly plan of a platform application it shows the annual plan's offer and the button to change; on Mybizz-FDA it shows the monthly plan only.
4. "Manage payment and invoices" asks Mgmt for a Paddle customer portal link (instance request `portal_link`) and opens it in a new tab.
5. The referral kit (rule 13), on the annual plan only: the link with a copy button; a post for LinkedIn, Facebook, X and WhatsApp, copied and opened in the platform's own share window as the blog's Share panel does (f-030); and the three switches `referral_banner_in_emails` (f-018 adds the banner to campaign emails, sequences and broadcasts), `referral_badge_on` (f-027's footer badge) and `referral_popup_on` (shown on the home page only, once per page load, with nothing stored on the visitor's device, since remembering a marketing pop-up is not strictly necessary storage under PECR regulation 6), all in `business_profile` (f-004) and False by default. The posts, banner, badge and pop-up ship in the release in the five languages.
6. With no `plan_summary` row, the tab shows only "No subscription is recorded for this app": no plan, amount, plan-change button, "Manage payment and invoices" or referral kit. Mgmt writes no row for a client without a subscription (`mb-5-mgmt` f-076); for a paying client the row arrives with Mgmt's next daily summary at the latest, and the tab then shows the plan.

### 1.8 The suspended pages

1. While `account_state` is suspended, every team page is replaced by one page. With reason `payment` it says "Payment is needed to continue", with the date the business will be closed to customers (day 31) and the exit date (day 37); an Owner sees "Manage payment" (1.7 step 4) and other team members are told to ask an Owner. With reason `exit` it says "This account is closing. Your data is copied into your business's own Cloudflare storage". With any other reason (the abuse and fair-use Suspend of [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md)) it says "This account is suspended; contact support@mybizz.live".
2. Settings, the Help button (f-007) and the data export (f-008) stay open to Owners.
3. While `public` is `closed`, the public website and the customer portal show "temporarily unavailable", with no mention of the reason. A suspension for abuse or fair use is always `closed`, so a harmful site goes dark at once.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `get_plan_summary` | Owner | — | The `plan_summary` row, or nothing when there is none | `not_allowed` |
| `change_plan` | Owner, fresh second factor | `plan`, `move_at` (Enterprise only) | — | `not_allowed`, `fresh_second_factor_needed`, `no_subscription`, `plan_not_offered`, `not_active`, `payment_failed`, `mgmt_unavailable`, `demo_read_only` |
| `get_portal_link` | Owner | — | A Paddle customer portal link | `not_allowed`, `no_subscription`, `mgmt_unavailable` |
| `get_referral_kit` | Owner | `platform` | The post text and share link | `not_allowed`, `not_annual` |
| `get_account_state` | Anyone | — | Whether suspended, the reason and dates the role may see | — |

Registered with f-012: the management action `plan_summary` (writes the row); the instance requests `change_plan` and `portal_link` (answered by `mb-5-mgmt` f-076, which gives `no_subscription`). The suspended pages read f-012 `is_suspended` and `account_state`.

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `plan_summary` | `get_plan_summary`, the tab | The management action `plan_summary` only |
| `business_profile` (f-004): `referral_banner_in_emails`, `referral_badge_on`, `referral_popup_on` | f-018, f-027, the pop-up | The tab, through f-004 |
| `config` (f-004): `account_state` | Every layout | The management actions `suspend`, `unsuspend` (f-012) |
| `activity_log` (f-001) | — | `plan_change_requested` |

## 4. Integrations

- Paddle, reached only by Mgmt (`mb-5-mgmt` f-076).
- Mgmt, through f-012.

## 5. Security

- **Role scope:** Owners only, as section 2.
- **Fresh second factor:** a plan change.
- **No card data** in any instance or in Mgmt (f-009 rule 3).
- **Audited:** every plan change request.

## 6. Text and languages

The tab, the referral kit, the payment-needed page and the "temporarily unavailable" page exist in English, French, German, Spanish and Italian: the tab and payment-needed page in the user's language, the public pages in the business's language (f-006). Amounts are shown as Paddle states them.

## Links

- **Governs:** [[[default:adr-global/adr-tiers-model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md) (prices and terms); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function); [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (the fair-use suspension); [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (marketing pop-up and storage under PECR); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:specifications-global/spec-client-activation-runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md) (provisioning after payment); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (moving to and from Enterprise); [[[default:shared-features/shared-f-012/specification]]](C:/dev/project-library-global/shared-features/shared-f-012/specification.md) (management actions and instance requests); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (registration and checkout); [[[default:shared-features/shared-f-007/scope]]](C:/dev/project-library-global/shared-features/shared-f-007/scope.md) (Help while suspended); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (data export while suspended); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (referral banner in emails); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) (footer badge); [[[default:shared-features/shared-f-030/scope]]](C:/dev/project-library-global/shared-features/shared-f-030/scope.md) (share window); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md).
- **Built from:** [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md); [[[default:shared-features/shared-f-013/shared-f-013-schema]]](C:/dev/project-library-global/shared-features/shared-f-013/shared-f-013-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-013/tests]]](C:/dev/project-library-global/shared-features/shared-f-013/tests.md).
- **Topics:** payments; business; outside services.
