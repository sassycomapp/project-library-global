---
title: "shared-f-014-specification"
updated: "2026-12-28"
doc-id: "mb-6564a131"
type: feature
tags: ["marketing", "security", "access and roles"]
aliases: ["mb-6564a131"]
---
# shared-f-014 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Signing in to a demo

1. The demo's sign-in page asks for an email address and says that the address is used only for this demo and its emails, is deleted from the demo at the nightly reset, is kept by Mybizz only with a Help message the prospect sends, for 30 days after its last reply, and is never used for marketing, with a link to the privacy policy of `mybizz.live`, where Mybizz is the controller. It sends a 6-digit code to the address, valid 10 minutes (`request_demo_code`), and keeps the address, the code's hash and its expiry in `anvil.server.session`. Codes are rate limited at 3 an hour per address and 10 an hour per network address, and every email of the demo, codes included, at 20 a day per address and 500 a day for the app (f-009 `check_rate`). The code email has a fixed subject and text in the chosen language, holding the code and nothing the visitor typed. Past a limit nothing is sent.
2. `demo_sign_in` checks the code, creates or reuses a user with `is_demo_visitor` True and that email address, and signs it in with the role Owner.
3. A role switcher in the top bar, shown only in demo mode, changes the signed-in demo user's role at once (`switch_demo_role`); the Customer role opens the customer portal as the sample customer.

### 1.2 Demo mode

`is_demo()` reads `config.demo_mode` (f-004). Each feature checks it:

| Feature | In demo mode |
|---|---|
| f-018 email | Sends an email only when a demo user's action caused it, to that user's proved address alone (every other recipient, copy and blind copy is removed), with "Demo" in the subject; the sign-in code of 1.1 step 1 is also sent; any other email is recorded and not sent. The sender is `demo_from` of `config` key `ses` (1.5), in place of `email_config.default_from`. The limits of 1.1 step 1 apply; an email past one is recorded with the reason `demo` and not sent |
| f-001 sign-in address | A demo user's address is set only by `demo_sign_in`; changing it is refused with `demo_read_only` |
| f-008 storage | Files are stored in the demo's own bucket; no nightly copy, history move or data export runs |
| f-032 payments | Uses each provider's test keys, held in the demo's Vault by Mybizz; the checkout shows the provider's test card |
| f-022 AI and voice | Each demo user has 20 AI requests and 10 voice answers a day, and each demo app a daily cap in Mgmt's gateway (`mb-5-mgmt` f-079); at the cap the demo says that today's demo AI limit is reached |
| f-002 Vault; f-001 users and permissions; f-004 business profile, domain and plan and billing tabs | Read-only, refused with `demo_read_only` |
| f-003 setup wizard | Shows every step with the sample business's answers, read-only |
| f-007 Help | Marks the message as from a demo, with the prospect's email address; a prospect sees only their own tickets |
| f-001 users list and audit views, and every list of users | Show only the sample business's team and the signed-in demo user; other demo users are left out |
| Every layout | The shared-demo banner of rule 5 |

### 1.3 The nightly reset

1. `demo_reset` runs every day at 00:30 UTC and acts only when `is_demo()` is True.
2. It empties every table except `config` and the Vault, deletes every object in the demo's bucket through `r2_service` (f-008), loads the product's sample business from f-015 with every date moved so that "today" in the sample is the current day, and removes every demo user. Mybizz enters the providers' test keys in the demo's Vault once; demo mode keeps the Vault read-only (f-002), so no key is ever held in the code.
3. A failure writes `error_log` and pushes `task_failed` (f-012); Mgmt alerts the developer (`mb-5-mgmt` f-073).

### 1.4 Mybizz's own front desk (f-014.2)

1. `mybizz.fda.mybizz.live` is provisioned as a client of Mybizz-FDA, with Mybizz as the client and its own reference number, and released with every client.
2. Its web form and webchat code lines are placed on `mybizz.live`; its replies follow the instance's own settings, written by Mybizz.

### 1.5 What a demo app is given (f-014.1)

The developer makes the resources and gives each value once, by hand, when the demo app is created and before `demo_mode` is switched on. Every key is typed by the developer.

Resources in Mybizz's own accounts:

| Resource | Where | How many |
|---|---|---|
| SES domain identity `demo.mybizz.live`, with its DKIM, MAIL FROM and DMARC records in Mybizz's Cloudflare | SES, `eu-west-1` | One, for every demo |
| SES configuration set `demo`, click and open tracking off, and SES tenant `demo` holding it and the identity | SES, `eu-west-1` | One, for every demo |
| IAM user `mybizz-demo-{product}`, whose only permission is `ses:SendEmail` and `ses:SendRawEmail` on that identity and configuration set, with `ses:FromAddress` equal to `{product}@demo.mybizz.live`; one access key | IAM | One per demo |
| R2 bucket `mybizz-demo-{product}`, with the CORS rule of f-008 specification 1.1 for the demo's own address and no lock rule | Cloudflare R2 | One per demo |
| R2 API token, Object Read and Write, for that bucket only | Cloudflare R2 | One per demo |

What the demo app is given:

| Name | Where | Needed by | How it is given |
|---|---|---|---|
| `encryption_key` | App Secrets, an encryption key | f-002 | Added in the Anvil editor, which generates it |
| `encryption_key_value` | App Secrets, a secret | f-002 keyed hashes | A new random 128-bit value, base64: the demo's exception of f-002 specification 1.1 |
| `event_push_token` | App Secrets, a secret | f-012 events, Help and AI and voice requests | The developer makes it in Mgmt's Demo tokens panel (`mb-5-mgmt` f-073) and pastes it |
| `mgmt_endpoint` | `config`, in Data Tables | f-012 | Mgmt's base address |
| The payment providers' test keys, where the product takes payments | The Vault | f-032 | The developer creates his Owner account in the demo and enters them |
| `aws_access_key_id`, `aws_secret_access_key` | App Secrets, secrets | f-018 sending | The access key of the demo's IAM user |
| `ses` | `config`, in Data Tables | f-018 sending | Region `eu-west-1`, tenant `demo`, configuration set `demo`, and `demo_from` `{product}@demo.mybizz.live` |
| `r2_access_key_id`, `r2_secret_access_key` | App Secrets, secrets | f-008 | The keys of the bucket's token |
| `r2_bucket` | `config`, in Data Tables | f-008 | The bucket's name and the account's R2 endpoint |
| Custom mail server | The app's Email service | Anvil's Users emails | `email-smtp.eu-west-1.amazonaws.com`, port 587, STARTTLS, with a password that opens nothing: a demo has no password sign-in, so it needs no Users email, and Anvil's own email service sends nothing (f-018 rule 1) |
| `demo_mode` | `config`, in Data Tables | Every feature of 1.2 | Set to True last |

A demo app has no `mgmt_bearer_token`: its releases are made by the developer (rule 9) and Mgmt never calls it. AI and voice go through Mgmt's gateway with `event_push_token`, so no provider key is given. No SES notification topic, received-email rule or SMTP credential is made for a demo: it receives no email, and SES's own suppression list stops a repeat to an address that bounced. The sign-in code and every other email are sent by the demo through f-018 (1.2), the only email path a demo has.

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
| `rate_limits` (f-009) | `request_demo_code`, `send_email` in demo mode | `request_demo_code`, `send_email` in demo mode |

## 4. Integrations

None of its own: email through f-018, files through f-008, events through f-012.

## 5. Security

- **No real data:** the demo holds only f-015's sample business and what prospects type, which the banner warns against and the nightly reset removes.
- **Sign-in:** an emailed code proves the address before the visitor can do anything.
- **A stranger cannot use a demo to email others:** to an address not yet proved, a demo sends only the code email, whose text nobody can change, at the limits of 1.1 step 1; every other email goes only to the signed-in user's own proved address (1.2); a demo user cannot change that address; and the IAM user's key can send only as the demo's own address. Anvil's Users emails are not sent (1.5).
- **Isolation:** the demo apps run on Mybizz's Anvil account, apart from every client instance, and hold no platform credential of any client.
- **`switch_demo_role`** refuses outside demo mode, so no role change exists in a client instance.

## 6. Text and languages

The sign-in page with its privacy notice, the banner, the role switcher, the AI-limit message and the demo email marker exist in English, French, German, Spanish and Italian, in the user's language (f-006); the sample business is in the language f-015 sets.

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and rate limits); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function); [[[default:security-global/threat-models/sec-authentication-session]]](C:/dev/project-library-global/security-global/threat-models/sec-authentication-session.md) (passwordless demo sign-in); [[[default:security-global/threat-models/sec-denial-of-service-resource-exhaustion]]](C:/dev/project-library-global/security-global/threat-models/sec-denial-of-service-resource-exhaustion.md) (limits on codes, email and AI); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (the nightly reset); [[[default:anvil-docs/server/sessions-and-cookies]]](C:/dev/project-library-global/anvil-docs/server/sessions-and-cookies.md) (the code kept in the session); [[[default:anvil-docs/users/logging-in-using-code]]](C:/dev/project-library-global/anvil-docs/users/logging-in-using-code.md) (signing the demo user in from server code); [[[default:anvil-docs/workflows/security/encrypting-secret-data]]](C:/dev/project-library-global/anvil-docs/workflows/security/encrypting-secret-data.md) (the demo's App Secrets); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md); [[[default:shared-features/shared-f-007/scope]]](C:/dev/project-library-global/shared-features/shared-f-007/scope.md); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md).
- **Built from:** [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md); [[[default:shared-features/shared-f-014/shared-f-014-schema]]](C:/dev/project-library-global/shared-features/shared-f-014/shared-f-014-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-014/tests]]](C:/dev/project-library-global/shared-features/shared-f-014/tests.md).
- **Topics:** marketing; security; access and roles.
