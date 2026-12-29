---
title: "shared-f-002-tests"
updated: "2026-12-28"
doc-id: "mb-a9cc5ba1"
type: test
tags: ["testing", "security"]
aliases: ["mb-a9cc5ba1"]
---
# shared-f-002 — Acceptance tests

Shared by every product that uses f-002. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-002-AT-01 | Stripe connected in test mode | Read the `vault` table and every settings table directly | The restricted key exists only as an encrypted `vault` value; no settings table holds it | 1, 4, 5 | SC |
| f-002-AT-02 | A new instance | Read the `vault` table and the instance's App Secrets | No platform credential is in `vault`; `get_platform_secret('mgmt_bearer_token')` returns the token | 2 | SC |
| f-002-AT-03 | An open Vault | `vault_save` with the name `my_key` | Refused with `unknown_name`; no row written | 3 | BR |
| f-002-AT-04 | A settings save function | Call it with a `stripe_secret_key` field | `AssertionError` is raised and not swallowed; nothing is saved | 4 | SC |
| f-002-AT-05 | Stripe connected | Call the payment settings read | The key field is `***` | 4 | SC |
| f-002-AT-06 | The code base | Search for `anvil.secrets` | Every call is in `vault_service` | 6 | SC |
| f-002-AT-07 | A signed-in Manager | Call each function of specification section 2 | Every call is refused with `not_allowed` | 7 | SC |
| f-002-AT-08 | An Owner whose second factor is 6 minutes old | `vault_open` with a right code | Refused with `fresh_second_factor_needed` | 7 | SC |
| f-002-AT-09 | An Owner who has just opened the Vault | `vault_open` again with the same code | Refused with `wrong_code` | 7 | SC |
| f-002-AT-10 | An open Vault | Wait 5 minutes with no action, then `vault_list` | Refused with `vault_closed` | 8 | SC |
| f-002-AT-11 | An enrolled Owner | 5 wrong codes, then a right code | The right code is refused with `locked` for 15 minutes; a `vault_locked` row exists; every Owner is emailed | 9, 10 | SC |
| f-002-AT-12 | Two active Owners | Owner A opens the Vault | Both Owners are emailed; a `vault_opened` row names Owner A; Mgmt receives the event; no email, row or event holds a value | 10 | SC |
| f-002-AT-13 | A month with Vault events | Run `vault_monthly_summary` | Every active Owner receives a summary listing each event of that month | 11 | LG |
| f-002-AT-14 | An open Vault with a saved key | `vault_list` | Name, feature, date and changer are returned; no value or part of one | 12 | SC |
| f-002-AT-15 | An open Vault | Save a test restricted key under `stripe_secret_key_live` | Refused with `value_refused` by f-032's check | 13 | BR |
| f-002-AT-16 | An open Vault | Delete `stripe_webhook_secret_live` | Refused with `not_owner_entry` | 13 | BR |
| f-002-AT-17 | An `owner` entry last changed 352 days ago | Run `vault_age_check` | Every active Owner is emailed; `age_warned_at` is set; no second email within 7 days | 14 | LG |
| f-002-AT-18 | An Owner with no `vault_codes` row | Open the Vault and confirm one code | A `vault_codes` row exists with the secret encrypted; the Vault is open | 15 | IN |
| f-002-AT-19 | An enrolled Owner | Request a code reset and follow the link | The `vault_codes` row is gone; every `vault` row is unchanged; the next opening asks for enrolment; a `vault_code_reset` row exists | 16 | IN |
| f-002-AT-20 | A reset link sent 11 minutes ago | Follow it | Refused with `link_expired`; the Vault code is unchanged | 16 | SC |
| f-002-AT-21 | Mgmt's view of a client | Look for any Vault value, Vault code or reset action | None exists | 17 | SC |
| f-002-AT-22 | A platform credential due for replacement | Mgmt replaces it | The settings file and its Mgmt copy hold the new value; after the restart the instance reaches Mgmt with it | 18 | IN |
| f-002-AT-23 | A demo instance | `vault_save` as the demo Owner | Refused with `demo_read_only` | Limits | DM |
| f-002-AT-24 | The Vault form | Open it in each of the five languages | Every text and message is in that language | — | LG |
| f-002-AT-25 | A demo app set up as f-014 specification 1.5 says | Run each feature that uses `keyed_hash`; look for an exit export | The hashes work with the demo's own `encryption_key_value`; no exit export exists | 5 | DM |

## Links

- **Built from:** [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md).
- **Topics:** testing; security.
