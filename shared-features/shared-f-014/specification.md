---
title: "shared-f-014-specification"
updated: "2026-12-24"
doc-id: "mb-6564a131"
---
# shared-f-014 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Signing in to a demo

1. The demo's sign-in page asks for an email address and says that the address is used only for this demo and its emails, is deleted from the demo at the nightly reset, is kept by Mybizz only with a Help message the prospect sends, for 30 days after its last reply, and is never used for marketing, with a link to the privacy policy of `mybizz.live`, where Mybizz is the controller. It sends a 6-digit code to the address, valid 10 minutes (`request_demo_code`), and keeps the address, the code's hash and its expiry in `anvil.server.session`. Codes are rate limited at 3 an hour per address and 10 an hour per network address (f-009 `check_rate`).
2. `demo_sign_in` checks the code, creates or reuses a user with `is_demo_visitor` True and that email address, and signs it in with the role Owner.
3. A role switcher in the top bar, shown only in demo mode, changes the signed-in demo user's role at once (`switch_demo_role`); the Customer role opens the customer portal as the sample customer.

### 1.2 Demo mode

`is_demo()` reads `config.demo_mode` (f-004). Each feature checks it:

| Feature | In demo mode |
|---|---|
| f-018 email | Sends an email only when a demo user's action caused it, to that user's proved address, with "Demo" in the subject; the sign-in code of 1.1 step 1 is also sent; any other email is recorded and not sent |
| f-032 payments | Uses each provider's test keys, held in the demo's Vault by Mybizz; the checkout shows the provider's test card |
| f-022 AI and voice | Each demo user has 20 AI requests and 10 voice answers a day, and each demo app a daily cap in Mgmt's gateway (`mb-5-mgmt` f-079); at the cap the demo says that today's demo AI limit is reached |
| f-002 Vault; f-001 users and permissions; f-004 business profile, domain and plan and billing tabs | Read-only, refused with `demo_read_only` |
| f-003 setup wizard | Shows every step with the sample business's answers, read-only |
| f-007 Help | Marks the message as from a demo, with the prospect's email address; a prospect sees only their own tickets |
| f-001 users list and audit views, and every list of users | Show only the sample business's team and the signed-in demo user; other demo users are left out |
| Every layout | The shared-demo banner of rule 5 |

### 1.3 The nightly reset

1. `demo_reset` runs every day at 00:30 UTC and acts only when `is_demo()` is True.
2. It empties every table except `config` and the Vault, loads the product's sample business from f-015 with every date moved so that "today" in the sample is the current day, and removes every demo user. Mybizz enters the providers' test keys in the demo's Vault once; demo mode keeps the Vault read-only (f-002), so no key is ever held in the code.
3. A failure writes `error_log` and pushes `task_failed` (f-012); Mgmt alerts the developer (`mb-5-mgmt` f-073).

### 1.4 Mybizz's own front desk (f-014.2)

1. `mybizz.fda.mybizz.live` is provisioned as a client of Mybizz-FDA, with Mybizz as the client and its own reference number, and released with every client.
2. Its web form and webchat code lines are placed on `mybizz.live`; its replies follow the instance's own settings, written by Mybizz.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `request_demo_code` | Anyone, demo only | `email` | — | `not_demo`, `email_invalid`, `rate_limited` |
| `demo_sign_in` | Anyone, demo only | `email`, `code` | The signed-in user | `not_demo`, `code_wrong`, `code_expired` |
| `switch_demo_role` | Demo user | `role` | — | `not_demo`, `not_allowed` |

Server-only:

| Function | Used by | Does |
|---|---|---|
| `is_demo` | Every feature of 1.2 | Reads `config.demo_mode` |
| `demo_reset` | Scheduled task, daily | 1.3 |

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `users` (f-001): `is_demo_visitor`, `role` | `demo_sign_in`, `switch_demo_role` | `demo_sign_in`, `switch_demo_role`, `demo_reset` |
| `config` (f-004): `demo_mode` | `is_demo` | Set once when the demo app is created |
| Every table | — | `demo_reset` |
| `rate_limits` (f-009) | `request_demo_code` | `request_demo_code` |

## 4. Integrations

None of its own: email through f-018, events through f-012.

## 5. Security

- **No real data:** the demo holds only f-015's sample business and what prospects type, which the banner warns against and the nightly reset removes.
- **Sign-in:** an emailed code proves the address, so no email can be sent to an address its owner did not enter; codes are rate limited.
- **Isolation:** the demo apps run on Mybizz's Anvil account, apart from every client instance, and hold no platform credential of any client.
- **`switch_demo_role`** refuses outside demo mode, so no role change exists in a client instance.

## 6. Text and languages

The sign-in page with its privacy notice, the banner, the role switcher, the AI-limit message and the demo email marker exist in English, French, German, Spanish and Italian, in the user's language (f-006); the sample business is in the language f-015 sets.
