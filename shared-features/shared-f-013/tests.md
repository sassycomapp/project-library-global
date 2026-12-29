---
title: "shared-f-013-tests"
updated: "2026-12-28"
doc-id: "mb-d4b8bbdb"
type: test
tags: ["testing", "payments"]
aliases: ["mb-d4b8bbdb"]
---
# shared-f-013 — Acceptance tests

Shared by every product that uses f-013. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-013-AT-01 | Paddle sandbox, a visitor in Canada | Open the pricing page and the checkout | Both show the CAD override; the checkout charges it exactly | 1 | BR |
| f-013-AT-02 | Every instance table and log after a payment | Search for card data | None | 2 | SC |
| f-013-AT-03 | A notification with a bad signature | Send it to `/_/api/paddle` | Rejected and logged; nothing changes | 3 | SC |
| f-013-AT-04 | A notification accepted | Look in Mybizz's bucket | It is stored as received in `paddle/YYYY-MM/` before Mgmt's action | 3 | IN |
| f-013-AT-05 | A failed renewal | Advance to day 7 | The team sees only the payment-needed page; the public website and portal work and send their emails | 4, 5 | BR |
| f-013-AT-06 | The same client | Advance to day 31 | The public website and portal show "temporarily unavailable", with no mention of payment; no email goes to customers; the nightly copy and heartbeat still run | 5 | BR |
| f-013-AT-07 | A client suspended on day 20 | Pay in Paddle | `unsuspend` arrives; every page is back at once | 4 | BR |
| f-013-AT-08 | A client unpaid on day 37 | Advance to day 37 | The subscription is cancelled and the exit runs; the client's bucket holds its data | 4 | DM |
| f-013-AT-09 | Signed in as Manager | Open the Plan and billing tab | Refused | 6 | SC |
| f-013-AT-10 | An annual client with 2 confirmed and 1 pending referral | Open the tab as Owner | The mock-up shows 12 months, the 2-month saving, 2 referral lines and Paddle's total exactly as stored; the pending business is listed | 6, 11 | BR |
| f-013-AT-11 | An Owner on the monthly plan, signed in 6 minutes ago | Change to annual | Refused with `fresh_second_factor_needed`; after a fresh second factor, Paddle bills the annual price at once with the month's credit, and the tab shows the change as requested until `plan_summary` is rewritten | 7, 9 | BR |
| f-013-AT-12 | An annual client with 3 credits, in the Paddle sandbox | Change to monthly; advance to the renewal date | Paddle charges the monthly price on that date and not before; the credits are lost | 9, 12 | BR |
| f-013-AT-13 | A Mybizz-FDA client | Open the tab | Only the monthly plan shows; no annual offer, no referral kit | 8, 10 | LG |
| f-013-AT-14 | A new client registered through a referral link | Pay its first annual plan, then refund it | The referral is pending, then confirmed, then pending again | 10 | BR |
| f-013-AT-15 | A referring client with 7 confirmed credits | The renewal completes | 5 credits are used, 2 stay in reserve; Paddle's renewal carried one discount of 5 months | 11 | BR |
| f-013-AT-16 | An annual client with credits | Cancel | The credits are lost; no cash is paid | 12 | BR |
| f-013-AT-17 | An annual Owner | Share to LinkedIn; switch on the badge and pop-up | The post and the share window carry the link and the discount line; the badge shows in the footer; the pop-up shows on the home page once per page load, and the browser holds no cookie, session or local storage entry for it | 13 | LG |
| f-013-AT-18 | A client suspended for abuse | Open a team page and the public website | The team page says the account is suspended and to contact support; the public website shows "temporarily unavailable" at once | 5 | SC |
| f-013-AT-20 | A paid client; a chargeback in the sandbox | Advance to day 7, then pay from the payment-needed page | The team sees the page; the payment restores the client at once | 4 | BR |
| f-013-AT-21 | An annual client with 2 credits | Choose the Enterprise plan | The tab says 2 credits will be lost before confirming; after it, no discount stands | 12 | BR |
| f-013-AT-19 | The tab, the kit, the payment-needed and unavailable pages | Open each in the five languages | Every text is in that language | — | LG |
| f-013-AT-22 | A `test` client instance with no `plan_summary` row, signed in as Owner with a fresh second factor | Open the tab in each of the five languages; call `change_plan` and `get_portal_link` directly | The tab says that no subscription is recorded and shows no button or kit; both calls are refused `no_subscription`; nothing reaches Paddle | 14 | IN |

## Links

- **Built from:** [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md); [[[default:shared-features/shared-f-013/specification]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md).
- **Topics:** testing; payments.
