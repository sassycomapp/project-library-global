---
title: "shared-f-002-specification"
doc-id: "mb-4960a0bb"
updated: "2026-12-28"
type: feature
tags: ["security", "outside services", "access and roles", "messages"]
aliases: ["mb-4960a0bb"]
---
# shared-f-002 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Where each credential is held

| Held in | What | Set by | Read by |
|---|---|---|---|
| App Server `encryption-key` option, name `encryption_key` | The instance's 128-bit AES key, base64 | Mgmt at New client, in the client's settings file | `vault_service` only, through `anvil.secrets.encrypt_with_key` and `decrypt_with_key` |
| App Server `secret` option `encryption_key_value` | The same value as `encryption_key`, for keyed hashes and the exit export | Mgmt at New client, in the client's settings file | `vault_service` only |
| App Server `secret` options | The platform credentials: `mgmt_bearer_token`, `event_push_token`, `aws_access_key_id`, `aws_secret_access_key`, `r2_access_key_id`, `r2_secret_access_key`, `oauth_state_key`, `google_calendar_client_id` and `google_calendar_client_secret` (where the product has calendar sync), `meta_app_id` and `meta_config_id` (where it has WhatsApp), the `test_copy` platform setting (`true` only in an Enterprise test copy, f-011) and the `restore_drill` platform setting (`true` only in a restore drill's scratch instance, f-008), held here rather than in the database because the test copy's tables are copied from the client's | Mgmt at New client and at each yearly replacement, in the client's settings file | `vault_service.get_platform_secret(name)` only |
| App Server `smtp-password` option | The SES SMTP password | Mgmt, in the client's settings file | Anvil's Email service |
| `vault` table | The client's keys (rule 1) | The Owner, or the instance for an `instance` entry | `vault_service.get_vault_secret(name)` only |

The client's settings file, its encrypted copy in Mgmt and its handling are in [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) section 3. The App Secrets service is in `anvil.yaml` with no stored values; on the App Server, every value comes from the settings file.

**The demo app's exception.** A demo app (f-014) is not a client instance: it runs on anvil.works with the values of [[[default:shared-features/shared-f-014/specification|f-014]]](C:/dev/project-library-global/shared-features/shared-f-014/specification.md), section 1.5. Its `encryption_key_value` is a random value of its own and differs from `encryption_key`, which anvil.works does not show. A demo holds no real data and has no exit export, so nothing in it relies on the two being one.

### 1.2 Opening the Vault

1. The Owner chooses Vault in Settings. If the Owner's last second factor is older than 5 minutes, the instance asks for it again (f-001, specification 1.5).
2. With no `vault_codes` row for the Owner, the instance starts enrolment (1.3).
3. Otherwise the Owner enters the 6-digit code. `vault_open` checks the lock counter `vault:{user row id}` (f-009), then the code with `pyotp`, accepting the current time step or the one before, and only a step later than `last_step`.
4. A wrong code adds one to the counter; the fifth locks the Vault for that Owner for 15 minutes, and 1.6 runs with `vault_locked`.
5. A right code clears the counter, stores the step in `last_step`, sets `vault_open_until` in `anvil.server.session` to 5 minutes ahead, and 1.6 runs with `vault_opened`.
6. Every Vault function checks `vault_open_until` and moves it 5 minutes ahead. A function called after that time fails with `vault_closed`. `vault_close`, leaving the Vault form and signing out clear it.

### 1.3 Enrolling a Vault code

1. `vault_start_enrolment` creates a base32 secret with `pyotp`, keeps it in `anvil.server.session`, and returns the `otpauth://` address the form shows as a QR code, labelled with the business name and the Owner's email.
2. `vault_confirm_enrolment` checks one code against it, then writes the `vault_codes` row with the secret encrypted, and 1.6 runs with `vault_code_enrolled`. The Vault is then open, as in 1.2 step 5.

### 1.4 Resetting a Vault code

1. A signed-in Owner with a fresh second factor calls `vault_request_code_reset`. The instance creates a random 32-byte token, stores its SHA-256 and an expiry 10 minutes ahead, and emails the link to that Owner's own address only.
2. The link calls `vault_complete_code_reset` with the token. A matching, unexpired token deletes that Owner's `vault_codes` row; no `vault` row is read or changed. 1.6 runs with `vault_code_reset`.
3. A token is used once; a second request replaces the first.

### 1.5 Entries

1. `vault_list` returns the registered names, each with its state: set or empty, feature, `entered_by`, `updated_at`, `updated_by`. Values are never returned.
2. `vault_save` takes a registered name entered by `owner` and a value, runs the registering feature's check if it has one, encrypts the value and writes the row. 1.6 runs with `vault_entry_saved`.
3. `vault_delete` removes an `owner` row after the Owner confirms a message naming the feature that stops working. 1.6 runs with `vault_entry_deleted`.
4. An `instance` entry is written and removed only by its feature, through `set_vault_secret_system` and `delete_vault_secret_system`; the audit row names the actor `system`.

### 1.6 What every Vault event does

For `vault_opened`, `vault_locked`, `vault_code_enrolled`, `vault_code_reset`, `vault_entry_saved` and `vault_entry_deleted`:

1. `write_audit` (f-001) writes the row, with the entry name in `object_id` where there is one, and never a value in `changes`.
2. Every active Owner is emailed: what happened, which Owner, when, and from which address.
3. The event is pushed to Mgmt (f-012), with no value and no name of a person.

### 1.7 Scheduled tasks

| Task | When | Does |
|---|---|---|
| `vault_monthly_summary` | 1st of the month, 06:00 UTC | Emails every active Owner the previous month's Vault events from `activity_log` |
| `vault_age_check` | Daily, 06:00 UTC | For each `owner` entry with `updated_at` older than 351 days, emails every active Owner and sets `age_warned_at`; repeats every 7 days until the entry is replaced |

### 1.8 Keeping credentials out of other tables

Every server function that saves a settings table checks the incoming fields against that table's credential fields before any other handler, with the guard of [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md). Its `AssertionError` is always raised again, never swallowed. Every function that returns settings returns `***` for a credential that is set. The client never sends a credential field back, even masked.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `vault_status` | Owner | — | Enrolled or not; locked until; open until | `not_allowed` |
| `vault_start_enrolment` | Owner, fresh second factor | — | `otpauth://` address | `not_allowed`, `fresh_second_factor_needed`, `already_enrolled`, `demo_read_only` |
| `vault_confirm_enrolment` | Owner, fresh second factor | `code` | — | `not_allowed`, `fresh_second_factor_needed`, `wrong_code`, `no_enrolment_started` |
| `vault_open` | Owner, fresh second factor | `code` | — | `not_allowed`, `fresh_second_factor_needed`, `not_enrolled`, `wrong_code`, `locked` |
| `vault_close` | Owner | — | — | — |
| `vault_list` | Owner, Vault open | — | The entries of 1.5 | `not_allowed`, `vault_closed` |
| `vault_save` | Owner, Vault open | `name`, `value` | — | `not_allowed`, `vault_closed`, `unknown_name`, `not_owner_entry`, `value_refused`, `demo_read_only` |
| `vault_delete` | Owner, Vault open | `name` | — | `not_allowed`, `vault_closed`, `unknown_name`, `not_owner_entry`, `demo_read_only` |
| `vault_request_code_reset` | Owner, fresh second factor | — | — | `not_allowed`, `fresh_second_factor_needed`, `not_enrolled`, `email_not_sent` |
| `vault_complete_code_reset` | The signed-in Owner the link was sent to | `token` | — | `link_invalid`, `link_expired` |

Server-only functions, not callable from the browser, all in `vault_service`:

| Function | Used by | Does |
|---|---|---|
| `get_vault_secret(name)` | Every feature with a registered name | Returns the decrypted value; raises `VaultEntryMissing` when the entry is empty |
| `set_vault_secret_system(name, value)`, `delete_vault_secret_system(name)` | The feature that registered an `instance` name | 1.5 step 4 |
| `get_platform_secret(name)` | f-008, f-012, f-018 | Returns a platform credential from App Secrets; raises `PlatformSecretMissing` |
| `keyed_hash(value)` | f-009, f-018, f-020, f-044 | HMAC-SHA-256 of the value with `encryption_key_value` |
| `get_encryption_key_for_exit()` | f-008 `exit_export` only | Returns `encryption_key_value` for the exit export |
| `register_check(name, check)` | A feature that checks values before saving | Adds the check `vault_save` runs |

A function that reads a credential logs only an error code on failure, never the exception object, the value or the request.

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `vault` | `vault_list`, `get_vault_secret`, `vault_age_check`, f-008's exit export | `vault_save`, `vault_delete`, `set_vault_secret_system`, `delete_vault_secret_system`, `vault_age_check` (`age_warned_at`) |
| `vault_codes` | `vault_open`, `vault_status`, `vault_complete_code_reset` | Enrolment, `vault_open` (`last_step`), reset |
| `rate_limits` (f-009) | `vault_open` | `vault_open` |
| `activity_log` (f-001) | `vault_monthly_summary` | `write_audit` |
| `users` (f-001) | Role, fresh second factor, Owners' emails | — |

## 4. Integrations

| Provider | Sent and received | On failure |
|---|---|---|
| Email through Amazon SES (f-018.2) | Event emails, reset links, monthly summaries, age warnings | The event still stands and is in `activity_log`; the failure is in `error_log`; `vault_request_code_reset` returns `email_not_sent` |
| Mgmt (f-012) | Vault events | Retried with the next heartbeat |

The registering feature makes the outside call that checks a value, for example f-032's call to Stripe.

## 5. Security

- **Role scope:** Owner only for every function in section 2; every function carries f-001's decorator.
- **Fresh second factor:** `vault_open`, enrolment and `vault_request_code_reset` (f-001 rule 15).
- **Audited:** every event of 1.6, with the Owner, address, time and entry name, never a value.
- **Level 3 controls:** the Vault is an administration and payment path (`ts-method.md` section 1): FIDO2 sign-in for every Owner (f-001), a fresh second factor and a single-use authenticator code on every opening, a 5-minute open window, a lock after 5 wrong codes, every event emailed to every Owner and pushed to Mgmt, and encryption with a key held outside the database.
- **Threat models:** the master key, secret exposure, rotation and access review documents in `security-global/secrets/` apply.

## 6. Text and languages

Every message below exists in English, French, German, Spanish and Italian, and is sent in each Owner's `language`:

1. Vault event email (opened, locked, code enrolled, code reset, entry saved, entry deleted).
2. Vault code reset link email.
3. Monthly Vault summary email.
4. Entry age warning email.
5. Every screen text and error message of section 2.

Vault entry names are fixed identifiers and are not translated; each is shown with its translated description from the registering feature.

## Links

- **Governs:** [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md) (the guard on settings saves); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (settings file with the key and platform credentials); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function); [[[default:security-global/secrets/sec-master-encryption-key-protection]]](C:/dev/project-library-global/security-global/secrets/sec-master-encryption-key-protection.md) (the encryption key); [[[default:security-global/secrets/sec-secret-exposure-response]]](C:/dev/project-library-global/security-global/secrets/sec-secret-exposure-response.md) (an exposed secret); [[[default:security-global/secrets/sec-secret-rotation-policy]]](C:/dev/project-library-global/security-global/secrets/sec-secret-rotation-policy.md) (yearly replacement and age warnings); [[[default:security-global/secrets/sec-secret-access-audit]]](C:/dev/project-library-global/security-global/secrets/sec-secret-access-audit.md) (audit of Vault events); [[[default:adr-global/adr-real-time-and-background-tasks]]](C:/dev/project-library-global/adr-global/adr-real-time-and-background-tasks.md) (scheduled tasks); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (Level 3 controls on payment and administration paths); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:anvil-docs/workflows/security/encrypting-secret-data]]](C:/dev/project-library-global/anvil-docs/workflows/security/encrypting-secret-data.md) (App Secrets and encrypt_with_key); [[[default:anvil-docs/api/anvil.secrets]]](C:/dev/project-library-global/anvil-docs/api/anvil.secrets.md) (the anvil.secrets calls); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (monthly summary and age check); [[[default:anvil-docs/server/sessions-and-cookies]]](C:/dev/project-library-global/anvil-docs/server/sessions-and-cookies.md) (how long the Vault stays open); [[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md); [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md).
- **Built from:** [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md); [[[default:shared-features/shared-f-002/shared-f-002-schema]]](C:/dev/project-library-global/shared-features/shared-f-002/shared-f-002-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-002/tests]]](C:/dev/project-library-global/shared-features/shared-f-002/tests.md).
- **Topics:** security; outside services; access and roles; messages.
