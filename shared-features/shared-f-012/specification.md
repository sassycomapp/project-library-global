---
title: "shared-f-012-specification"
updated: "2026-12-28"
doc-id: "mb-eba28179"
type: feature
tags: ["hosting", "security", "outside services"]
aliases: ["mb-eba28179"]
---
# shared-f-012 — Specification

Rule numbers are those of `scope.md`. Why the channels are built this way is in [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md).

## 1. Behaviour

### 1.1 The management endpoint

1. `@anvil.server.http_endpoint("/management/:action", methods=["POST"])` serves `/_/api/management/{action}`. It reads the `Authorization: Bearer` header and compares it in constant time with `mgmt_bearer_token` (f-002 `get_platform_secret`). A missing or wrong token returns 401, writes `mgmt_call_refused` to the audit trail and counts against `ip:{address}` (f-009); an action not registered returns 404.
2. The body is JSON; the action's function receives it as keyword arguments and returns a JSON-safe result. The endpoint returns 200 with `{"ok": true, "result": ...}`, or 409 with `{"ok": false, "error": code}` for a refused action. Every call writes `mgmt_call` with the action name to the audit trail.
3. Each feature registers its actions with `register_management_action(name, fn)` at import. The endpoint's own actions:

| Action | Does | Result |
|---|---|---|
| `health` | Reads the health of 1.5 | The health |
| `status` | Reads `account_state`, the release tag and the product's feature switches (f-004) | The status |
| `suspend` | Sets `account_state` to `{"state": "suspended", "reason": reason, "since": now, "public": public}`, where `reason` is `payment`, `abuse`, `fair_use` or `exit` and `public` (`open` or `closed`) is required; abuse, fair use and exit are always `closed` (f-013 specification 1.6 and 1.8) | — |
| `unsuspend` | Sets `account_state` to `{"state": "active"}` | — |
| `import_pause` | Sets `config.import_pause` (f-004) to the bool `on` given, true or false, called by Mgmt under `adr-fair-use-limits` | — |
| `exit_disconnect` | Runs every function registered with `register_exit_disconnect(fn)` (f-046, f-047), each in turn; one that fails does not stop the others | Each function's outcome |

Registered by other features (each in its own specification): `create_owner_account` (f-001), `create_wizard_steps` (f-003), `set_platform_config` (f-004), `pre_release_backup`, `restore_from_backup`, `exit_export`, `storage_check`, `backup_status` (f-008), `email_pause` (f-018), `connect_calendar_code` (f-031), `push_notification` (the notification system, spec-mastertemplate-notification-system), `plan_summary` (f-013), `whatsapp_event` (f-046).

### 1.2 The event push

1. `push_event(kind, data)` checks that `data` holds no value of the never-logged list (f-009 rule 4), except the Owners' emails of `owners_changed` and the business name of `business_name_changed` (rule 7), writes a `mgmt_outbox` row and launches `send_outbox` as a background task; it returns at once.
2. `send_outbox` sends the waiting rows oldest first to Mgmt's `POST /_/api/events/receive`, with `Authorization: Bearer` and the `event_push_token`, a JSON body of `kind`, `data` and `occurred_at`, 10 s timeout. A row is deleted when Mgmt answers 200; on any other answer it stops, records the attempt, and leaves the rest for the next heartbeat.
3. The heartbeat calls `send_outbox` first. Rows older than 7 days are deleted and their number is carried in the next heartbeat as `events_dropped`.

### 1.3 Instance requests

1. `request_mgmt(action, data)` sends `POST` to Mgmt's `/_/api/instance/{action}` with `Authorization: Bearer` and the `event_push_token`, a JSON body and a 10-second timeout (30 seconds for the gateway's actions), and returns Mgmt's JSON answer.
2. Mgmt answers 200 with `{"ok": true, "result": ...}`, or 409 with `{"ok": false, "error": code}`; a 401, any other status, a timeout or no connection raises `MgmtUnavailable`, which the calling function returns as `mgmt_unavailable`.
3. The actions are Mgmt's (`mb-5-mgmt` f-071, f-078): `domain_records` (f-003 `request_domain_records`), `help_message`, `list_tickets`, `get_ticket`, `ticket_reply` (f-007); `change_plan`, `portal_link` (f-013, answered by `mb-5-mgmt` f-076); `ai_text`, `ai_transcribe`, `ai_speak` (f-022, f-023, f-045, f-046, answered by `mb-5-mgmt` f-079); `whatsapp_connect`, `whatsapp_disconnect` (f-046, answered by `mb-5-mgmt` f-074). `data` follows rule 7: a Help message carries its sender's name, email address and role, as f-007 rule 2 names.
4. A request is not queued: the calling feature decides what happens when Mgmt cannot be reached (scope rule 9).
5. Mgmt knows the calling instance by the token's hash (rule 6) and answers `list_tickets`, `get_ticket` and `ticket_reply` only for that instance's tickets, filtered by the user the instance names (f-007 rule 6). A demo app's token is accepted for the four Help actions and the three gateway actions only.

### 1.4 The error threshold

1. A background task failure writes `error_log` and pushes `task_failed` with the task name.
2. An unhandled server error writes `error_log` with its place (module and function). When the same place has 5 rows within 15 minutes, `error_threshold` is pushed with the place and the count; the same place is pushed again at most once an hour.

### 1.5 The heartbeat

1. `send_heartbeat` runs every 15 minutes and sends to `POST /_/api/events/receive` with kind `heartbeat`:

| Field | From |
|---|---|
| `release` | The release tag of the running image |
| `schema_fingerprint` | A SHA-256 of the instance's table names and columns |
| `errors_15m`, `task_failures_15m` | `error_log` |
| `tasks_running` | The background tasks running now |
| `database_size` | PostgreSQL's size of the client's database |
| `last_active` | f-001 `latest_team_sign_in` |
| `events_waiting`, `events_dropped` | `mgmt_outbox` |
| `account_state` | `config` |
| `channel_status` | f-048 `channel_status`, each channel's state, where the product has f-048 |
| `ai_fallback` | `config.ai_fallback` (f-022), where the product has f-022.2 |

2. Once per local day, when `usage_last_sent` is not today, the heartbeat also carries `usage`: each figure registered with `register_usage(name, fn)`, counting no sample row (f-015), for example email volume (f-018), last booking date (f-031), active members (mb-2-subs f-050) or taxed sales (f-033); then `usage_last_sent` is set.
3. If Mgmt cannot be reached the heartbeat is not queued; the next one carries the current figures.

## 2. Server functions

No server function is callable from the browser. Server-only:

| Function | Used by | Does |
|---|---|---|
| `register_management_action(name, fn)` | Every feature Mgmt calls | 1.1 step 3 |
| `register_exit_disconnect(fn)` | f-046, f-047 | `exit_disconnect` (1.1) |
| `push_event(kind, data)` | f-001, f-002, f-003, f-009 and every feature that tells Mgmt something | 1.2 |
| `register_usage(name, fn)` | Every feature with a usage figure | 1.5 step 2 |
| `imports_paused()` | Every bulk import | True while `config.import_pause` is true; the import is then refused with `imports_paused` |
| `request_mgmt(action, data)` | f-003, f-007, f-013, f-022, f-023, f-045, f-046 | 1.3 |
| `send_outbox`, `send_heartbeat` | Background task; scheduled task every 15 minutes | 1.2, 1.5 |
| `is_suspended()` | f-013's suspended state, every layout | Reads `account_state` |

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `mgmt_outbox` | `send_outbox`, `send_heartbeat` | `push_event`, `send_outbox` |
| `config` (f-004): `account_state`, `usage_last_sent`, `import_pause` | `status`, `is_suspended`, `send_heartbeat`, `imports_paused` | `suspend`, `unsuspend`, `send_heartbeat`, `import_pause` |
| `error_log` (`authoritative-schema`) | 1.4, `send_heartbeat` | 1.4 |
| `activity_log` (f-001) | — | `mgmt_call`, `mgmt_call_refused` |

## 4. Integrations

Mgmt only: its `/_/api/events/receive` endpoint for events and heartbeats (`mb-5-mgmt` f-073), and its `/_/api/instance/{action}` endpoint for instance requests (f-071, f-074, f-076, f-078, f-079).

## 5. Security

- **Two tokens per instance:** `mgmt_bearer_token` (Mgmt to the instance) and `event_push_token` (the instance to Mgmt), held as platform credentials in the settings file (f-002), each unique to the instance, so one instance's tokens reach no other.
- **Constant-time comparison**, a refused call audited and rate limited, TLS only.
- **Content:** rule 7, checked by `push_event` and by test.

## 6. Text and languages

f-012 has no screen. The suspended state's wording is f-013's.

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (endpoints, rate limits and roles); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every endpoint and callable function); [[[default:security-global/requirements/sec-requirements-third-party-integration]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-third-party-integration.md) (calls out and in); [[[default:security-global/cloud/sec-management-service-authentication]]](C:/dev/project-library-global/security-global/cloud/sec-management-service-authentication.md) (bearer tokens in both directions); [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (the import pause); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (the management endpoint); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/authentication]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/authentication.md) (reading the Authorization header); [[[default:anvil-docs/external-resources/http-apis/making-http-requests/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/making-http-requests/quickstart.md) (events and requests to Mgmt); [[[default:anvil-docs/server/background-tasks/defining-and-running]]](C:/dev/project-library-global/anvil-docs/server/background-tasks/defining-and-running.md) (sending the outbox); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (the 15-minute heartbeat); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (rate counting and the never-logged list); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (AI fallback state and gateway calls); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (channel status in the heartbeat); [[[default:specifications-global/spec-mastertemplate-notification-system]]](C:/dev/project-library-global/specifications-global/spec-mastertemplate-notification-system.md) (the push_notification action); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md); [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md); [[[default:shared-features/shared-f-047/scope]]](C:/dev/project-library-global/shared-features/shared-f-047/scope.md); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-007/scope]]](C:/dev/project-library-global/shared-features/shared-f-007/scope.md); [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md); [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md).
- **Built from:** [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md); [[[default:shared-features/shared-f-012/shared-f-012-schema]]](C:/dev/project-library-global/shared-features/shared-f-012/shared-f-012-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-012/tests]]](C:/dev/project-library-global/shared-features/shared-f-012/tests.md).
- **Topics:** hosting; security; outside services.
