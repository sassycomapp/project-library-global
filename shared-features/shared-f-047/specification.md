---
title: "shared-f-047-specification"
updated: "2026-12-28"
doc-id: "mb-5a7c50f3"
type: feature
tags: ["messages", "outside services", "security"]
aliases: ["mb-5a7c50f3"]
---
# shared-f-047 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Connecting the phone (f-047.1)

1. The wizard step and Settings → Channels → SMS (Owner) show the steps to download SMSGate from its maker's GitHub page and install it on the client's Android phone, switch on cloud server mode, set a ping interval of 10 minutes (Settings → Ping; the app sends no ping until one is set) and copy its details, then the notice of rule 7 with "I understand".
2. The Owner enters the username, password, signing key, encryption passphrase and the phone's number (E.164). They are saved as `owner` Vault entries `smsgate_username`, `smsgate_password`, `smsgate_signing_key` and `smsgate_passphrase` (f-002 1.5); the number goes to `channel_status.detail`.
3. `connect_sms` calls SMSGate's cloud API (`https://api.sms-gate.app/3rdparty/v1`) with the username and password:
   - `GET /devices` must return the device; its id and `lastSeen` go to `channel_status.detail`;
   - `POST /webhooks` registers `https://{instance address}/_/api/sms` once for each of the events `sms:received`, `sms:sent`, `sms:delivered`, `sms:failed` and `system:ping` (one registration holds one event), replacing any earlier registration of the instance;
   - a test text to the Owner's mobile number confirms sending, its text and number encrypted with the passphrase.
   On success `channel_status` `sms` is `connected`.
4. Disconnect (Owner) deletes the webhooks through the API, deletes the four Vault entries and sets `channel_status` `unconfigured`. The same steps are registered with f-012 `register_exit_disconnect`, which client exit (`mb-5-mgmt` f-071) runs.

### 1.2 Receiving and sending (f-047.2)

1. `/_/api/sms` reads the raw body and checks `X-Signature` as the HMAC-SHA-256 of the body and `X-Timestamp` with `smsgate_signing_key`, in constant time, and that the timestamp is within 5 minutes; a failure returns 401, stores nothing and counts toward rule 6 (one item per hour at most).
2. `sms:received`: the text arrives in plain form over HTTPS, straight from the phone; SMSGate's end-to-end encryption does not cover incoming webhooks, and its cloud server does not carry them. f-048 stores it with `external_id` the SMSGate message id (a repeat is ignored), `channel` `sms` and the sender (`sender`) in E.164 form; the burst, opt-out, contact match and draft follow as f-048.
3. `send_sms(message)` checks, in order: `channel_status` is `connected`; the contact is not `do_not_contact`; the text is at most 640 characters (else `too_long`, returned for editing); the f-048 outbound limit. It then posts one message to `POST /messages` with one phone number and the text, both encrypted with the passphrase (`isEncrypted` true), and the device id, and stores the SMSGate id on the outbound message.
4. `sms:sent`, `sms:delivered` and `sms:failed` update the outbound message's status; `sms:failed` raises an item.
5. The inbox and the approval screen show the segment count of a draft (f-043 1.3 step 3).

### 1.3 Phone health (f-047.3)

1. `system:ping` and every webhook update `channel_status.detail.last_seen`.
2. The task `check_sms_device` (every 15 minutes) reads `lastSeen` through `GET /devices`; a phone not seen for 30 minutes sets `channel_status` `disconnected` and raises a high-priority item naming the phone and the time last seen; the next sign of life sets `connected` and closes the item.
3. While `disconnected`, approved texts wait as `approved` and are sent in order once the phone is back, unless they are more than 24 hours old, in which case they wait for a team member to send or discard them.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `connect_sms` | Owner | — (Vault entries saved) | Channel status | `device_not_found`, `auth_failed`, `send_failed` |
| `disconnect_sms` | Owner | — | Channel status | — |
| `send_sms_test` | Owner | — | Sent | `not_connected` |

Server-only: `send_sms`; the HTTP endpoint `/_/api/sms`; the task `check_sms_device`.

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| Vault `smsgate_*` (f-002) | `connect_sms`, `send_sms`, `/_/api/sms`, the task | The Owner; deleted by `disconnect_sms` |
| `channel_status` `sms` (f-048) | The channel screens, f-049 | Connect, disconnect, webhooks, the task |
| `messages` (f-048) | The inbox | `/_/api/sms`, `send_sms` |

## 4. Integrations

| Service | Use | When it fails |
|---|---|---|
| SMSGate cloud server, with the client's own credentials | Send, webhooks, device status | Texts wait as `approved`; the phone item is raised |
| The client's Android phone and mobile plan | Carries every text | As above |

## 5. Security

- End-to-end encryption keeps message text unreadable to SMSGate's cloud server; the passphrase is held only in the Vault and on the phone. Incoming texts go from the phone to the instance over HTTPS and do not pass through that server.
- Every webhook is signed and time-checked; the signing key is in the Vault.
- The credentials reach only the client's own SMSGate account; Mybizz holds no SMSGate account or key.

## 6. Text and languages

The connection steps and the notice in the five languages; replies in the customer's language (f-048).

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) (Vault entries); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (disconnect at client exit); [[[default:shared-features/shared-f-043/scope]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md) (segment count of drafts); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (the SMS webhook); [[[default:anvil-docs/external-resources/http-apis/making-http-requests/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/making-http-requests/quickstart.md) (calling SMSGate); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (checking the phone); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md).
- **Built from:** [[[default:shared-features/shared-f-047/scope]]](C:/dev/project-library-global/shared-features/shared-f-047/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-047/tests]]](C:/dev/project-library-global/shared-features/shared-f-047/tests.md).
- **Topics:** messages; outside services; security.
