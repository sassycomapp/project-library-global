---
title: "shared-f-014-scope"
updated: "2026-12-28"
doc-id: "mb-bf32bb9d"
type: feature
tags: ["marketing", "business", "access and roles"]
aliases: ["mb-bf32bb9d"]
---
# shared-f-014 — Scope

## Purpose

A prospect sees the real product working before paying, with no free trial and no cost to Mybizz per prospect: a demo app per platform application, full of a sample business, and for Mybizz-FDA, Mybizz's own front desk answering the prospect's own enquiry.

## Parts

| Part | Name | What it covers |
|---|---|---|
| f-014.1 | Demo app with sample data | Rules 1 to 10 and 13 to 15 |
| f-014.2 | Trial on Mybizz's own front desk at `mybizz.live` | Rules 11 and 12 |

## Rules

1. No Mybizz application offers a free trial or a money-back guarantee ([[[default:shared-features/shared-f-014/decisions/adr-no-free-trial]]](C:/dev/project-library-global/shared-features/shared-f-014/decisions/adr-no-free-trial.md)).

### f-014.1 Demo app with sample data

2. Each platform application has one demo app, at `demo-{product}.mybizz.live` (`demo-cs`, `demo-subs`, `demo-ecom`), on Mybizz's Anvil Business account, running the product's current release with `config.demo_mode` on. There is no empty "try" app (decision 28).
3. The demo app holds the product's sample business, from f-015, and nothing else; no client data is ever in it.
4. A prospect signs in with an email address, proved by a code sent to it, after a notice that the address is used only for this demo and its emails, is deleted from the demo at the nightly reset, is kept by Mybizz only with a Help message the prospect sends, for 30 days after its last reply, and is never used for marketing; the prospect then picks any role (Owner, Manager, Admin, Staff or Customer), switching role at any time. A demo sign-in has no password and no second factor, because the demo holds no real data and grants nothing outside the demo.
5. The demo is shared by every prospect at once. A banner on every page says so and asks the prospect not to enter real personal data. No demo user ever sees another demo user's email address: the users list, the audit views and every other list of users show only the sample business's team and the signed-in demo user.
6. In demo mode, an email goes only to the prospect whose action caused it, at the proved address; an email with no prospect behind it (a reminder, a sequence step) is not sent. Payments run in the providers' test mode, with the test card shown on screen. AI and voice run within a daily allowance per prospect and a daily cap per demo app.
7. In demo mode the Vault, users and permissions, the domain, plan and billing, and the business profile are read-only. The setup wizard shows every step filled in with the sample business's answers, read-only, so a prospect sees the whole setup without typing (decision 28).
8. Every night the demo app is reset: every table but `config` and the Vault is emptied, its bucket is emptied, the sample business is loaded again with its dates moved to the current day, and every demo sign-in is removed. A failed reset is pushed to Mgmt (f-012).
9. Each release reaches the demo apps at the test client instance stage, so the demo always shows the current product.
10. The demo's Register button opens the product's registration (f-003); a Help message from a demo is marked as one (f-007 rule 10).
13. A demo app holds credentials of its own and none of any client's. The developer gives each one by hand before demo mode is switched on; a demo app is not provisioned by Mgmt, and Mgmt never calls it.
14. A demo app sends every email through Amazon SES in Mybizz's AWS account (f-018 rule 1), from one demo address of its own, with a key that can send from that address and do nothing else. The sign-in code is the only email it sends to an address not yet proved: a fixed text holding the code, and nothing a visitor typed. Every other email goes to the proved address of the demo user who caused it and to no one else. A demo app sends at most 20 emails a day to one address and 500 a day in all.
15. A demo app keeps its files in a bucket of its own in Mybizz's Cloudflare account, owned by Mybizz, with a key for that bucket only. The nightly reset empties it.

### f-014.2 Trial on Mybizz's own front desk

11. Mybizz runs its own Mybizz-FDA instance as the front desk of `mybizz.live`: a normal client instance, `mybizz.fda.mybizz.live`, made as an `own` client (`mb-5-mgmt` f-070), with no registration and no payment, and never in demo mode. A prospect tries Mybizz-FDA by sending an enquiry through the web form or webchat on `mybizz.live` and receiving the reply, under every hard rule of Mybizz-FDA.
12. The enquiries are Mybizz's own records, with Mybizz as controller, under the privacy policy of `mybizz.live`; the instance publishes that policy as its own Privacy Policy (f-026), so the links beside its web form and webchat open it.

## Limits

- The sample business, its data and its loading are f-015's.
- Mybizz's website, `mybizz.live`, and its pricing page are Mybizz's marketing, not a product feature.

## Depends on

- f-001: demo sign-ins (`users.is_demo_visitor`) and roles.
- f-002, f-003, f-004: their read-only demo behaviour.
- f-008: the bucket; f-009: rate limits.
- f-007, f-012, f-015, f-018, f-022, f-032: Help, events, sample data, email, AI allowance and test-mode payments.

## Links

- **Governs:** [[[default:shared-features/shared-f-014/decisions/adr-no-free-trial]]](C:/dev/project-library-global/shared-features/shared-f-014/decisions/adr-no-free-trial.md) (no free trial or money-back guarantee).
- **Uses:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (demo sign-ins and roles); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) (read-only Vault in demo); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (read-only wizard in demo); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (read-only settings in demo); [[[default:shared-features/shared-f-007/scope]]](C:/dev/project-library-global/shared-features/shared-f-007/scope.md) (Help from a demo); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (the demo's bucket); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (rate limits); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (events to Mgmt); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (the sample business); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (email in demo mode); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (the AI allowance); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (test-mode payments); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (the Privacy Policy on the trial front desk).
- **Tested by:** [[[default:shared-features/shared-f-014/tests]]](C:/dev/project-library-global/shared-features/shared-f-014/tests.md).
- **Topics:** marketing; business; access and roles.
