---
title: "shared-f-046-specification"
updated: "2026-12-28"
doc-id: "mb-d7a1f695"
type: feature
tags: ["messages", "outside services", "security"]
aliases: ["mb-d7a1f695"]
---
# shared-f-046 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Connecting the number (f-046.1)

1. While `whatsapp_available` (f-004, Mgmt only) is false, the WhatsApp wizard step (f-003) and the WhatsApp screens are hidden.
2. Connect WhatsApp (Owner) calls `start_whatsapp_connect`, which sends the Owner to Mybizz's connect page `https://mgmt.mybizz.live/_/api/whatsapp/connect` (`mb-5-mgmt` f-074) with a signed `state` (built and signed as f-031 specification 1.8 step 1). The page opens Meta's Embedded Signup, at the generally available version Mybizz's Meta app is configured for, with Mybizz's app id and configuration id (the platform values `meta_app_id` and `meta_config_id`, f-002, passed by the instance). Meta opens Embedded Signup only from a domain listed in Mybizz's app, so it runs on this page and not on the client's address. Meta offers the coexistence path itself when the number is already used in the WhatsApp Business app.
3. On completion the connect page sends the authorisation code, the WhatsApp Business account id, the phone number id, the sign-up path and the `state` to the relay, which checks the `state`, passes them to that instance's management action `connect_whatsapp_code` and returns the browser to the instance. The instance checks the `state` again and calls the instance request `whatsapp_connect` to Mgmt (f-012). Mgmt (`mb-5-mgmt` f-074):
   - exchanges the code for the business token with Mybizz's app secret;
   - subscribes Mybizz's app to the client's WhatsApp Business account;
   - registers the phone number, except on the coexistence path, where Meta has already registered it;
   - on the coexistence path, asks Meta to synchronise the app's contacts and history (`smb_app_data`, `smb_app_state_sync` and `history`, once each), which Meta requires within 24 hours; nothing of what Meta then sends is kept;
   - records the phone number id and account id against the instance in its registry (f-070);
   - returns the business token, which the instance stores in the Vault (f-002) as `whatsapp_token`.
4. The instance then submits Mybizz's templates (1.4) to the client's account, writes `channel_status` `whatsapp` `connected` with the number, account id and phone number id in `detail` (f-048), and sends a test message to the Owner's number on request. The page tells the Owner to add a payment method to the WhatsApp Business account in Meta's settings, since Meta stops delivering without one once the free allowance is used.
5. Disconnect (Owner) removes the app subscription with the business token, calls the instance request `whatsapp_disconnect` so Mgmt deletes its registry entry, deletes `whatsapp_token`, and sets `channel_status` `unconfigured`. The same steps are registered with f-012 `register_exit_disconnect`, which client exit (`mb-5-mgmt` f-071) runs.

### 1.2 Receiving messages (f-046.2)

1. Meta sends every webhook of Mybizz's app to Mgmt's relay `https://mgmt.mybizz.live/_/api/whatsapp/webhook`. Mgmt checks `X-Hub-Signature-256` with the app secret and posts to each instance's management endpoint action `whatsapp_event` only the entries of its own number (f-012, `mgmt_bearer_token`). It answers Meta with 200 only after the instance accepts, so Meta retries on failure, and it stores no message content.
2. `whatsapp_event` checks that the phone number id and account id are the instance's own, then handles each item:
   - **Message:** f-048 stores it with `external_id` the WhatsApp message id (a repeat is ignored), `channel` `whatsapp`, the sender's number in E.164 form, and `metadata.window_ends_at` 24 hours after it; the burst, opt-out, contact match and draft follow as f-048.
   - **Voice note:** the instance downloads it with the business token, sends it to Groq Whisper through Mgmt's gateway (f-079, `ai_usage` purpose `whatsapp_transcribe`) and keeps only the text, marked as a voice note.
   - **Image or PDF document up to 5 MB:** downloaded into memory; its first bytes are checked against the signature of the type Meta declares in `mime_type` (JPEG, PNG, WebP or PDF). Only a match is saved, through f-008 `r2_service` in `whatsapp/media/{year}/{month}/` with that type, linked in `messages.metadata`; a mismatch is handled as another kind. A caption is the message text. Team members open a file only through a 5-minute `signed_url` (f-008), never a public link.
   - **Other kinds, or larger files:** stored as a note of the kind; the reply asks the customer to write the question as text.
   - **Message sent from the WhatsApp Business app (coexistence echo):** stored as an `outbound` `sent` message with `metadata.sent_from_phone`.
   - **Status (sent, delivered, read, failed):** updates the outbound message; `failed` raises an item (rule 8).
   - **Template status, template category and phone number quality:** update `whatsapp_templates` or `channel_status`; rejected, paused, disabled, a category other than `utility`, a flagged quality rating or a messaging restriction raises an item (rule 8).
3. The first reply of each new WhatsApp conversation (no message from that contact in the last 30 days) ends with one line in the customer's language asking the customer to reply YES to receive follow-ups and booking reminders in this chat, and saying that STOP ends all messages; sending it sets `metadata.whatsapp_followup_notice` on that message. A customer's message that is only YES, or its equivalent in the five languages, after that line sets `metadata.whatsapp_followup_consent` on the customer's message.

### 1.3 Sending replies (f-046.3)

1. f-049 hands each approved or allowed reply to `send_whatsapp(message)`, which checks, in order: `channel_status` is `connected`; the contact is not `do_not_contact`; the f-048 outbound limit; and whether the 24-hour window of the contact's last inbound WhatsApp message is open.
2. In the window: a text message of at most 4,096 characters is sent through the Cloud API with the business token; a longer reply is refused for editing (`too_long`).
3. Outside the window, a reply goes as the template `reply_waiting` ("We have answered your message about {topic}. Reply to this message to read our answer."), with the reply held as `approved`. The customer's next message reopens the window, and the held reply is sent at once.
4. A follow-up (f-021) or a booking confirmation or reminder (f-031) outside the window uses its template, only for a contact with a `whatsapp_followup_consent` message and no opt-out (rule 6); otherwise f-021 and f-031 use the contact's other channel.

### 1.4 Templates

1. Mybizz ships four templates of category `utility` in the five languages: `reply_waiting`, `enquiry_follow_up`, `booking_confirmation` and `booking_reminder`. Their text uses only the business name, the customer's first name, the topic, the service and the booking time as variables. Each is submitted to the client's account on connect, in the business language and the other four languages.
2. A template is used only while `approved` and of category `utility`. Without an approved template in the customer's language, the business language is used; without one at all, the message waits and an item is raised.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `start_whatsapp_connect` | Owner | — | The connect page's address | `not_available` |
| `connect_whatsapp` | The Owner named in `state`, through `connect_whatsapp_code` | `state`, code, account id, phone number id, sign-up path | Channel status | `not_available`, `connect_failed` |
| `disconnect_whatsapp` | Owner | — | Channel status | — |
| `send_whatsapp_test` | Owner | — | Sent | `not_connected` |
| `resubmit_template` | Owner, Manager | Template | Template | `not_connected` |
| `get_whatsapp_settings` | Owner | — | Availability, number, state and templates | `not_allowed` |

Server-only: `send_whatsapp`; the management endpoint actions `whatsapp_event` and `connect_whatsapp_code`; the instance requests `whatsapp_connect` and `whatsapp_disconnect` (f-012).

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `whatsapp_token` (Vault, f-002) | `send_whatsapp`, media download, templates | `connect_whatsapp`; deleted by `disconnect_whatsapp` |
| `whatsapp_templates` | `send_whatsapp` | Connect, template webhooks, `resubmit_template` |
| `channel_status` `whatsapp` (f-048) | The channel screens, f-049 | Connect, disconnect, quality webhooks |
| `messages` (f-048) | The inbox | `whatsapp_event`, `send_whatsapp` |

## 4. Integrations

| Service | Use | When it fails |
|---|---|---|
| Meta WhatsApp Cloud API (Graph API), with the client's business token | Send, media download, templates, subscription | The message stays `approved`, retried 3 times over 15 minutes, then `failed` with an item |
| Mgmt's WhatsApp relay and code exchange (`mb-5-mgmt` f-074) | Webhooks in, the connect page, connect and disconnect | Meta retries webhooks; connect shows `connect_failed` |
| Groq Whisper through Mgmt's gateway (f-079) | Voice notes | The message is kept as a voice note without text; an item asks the team to listen in WhatsApp |

## 5. Security

- Mybizz's app secret is held only in Mgmt; the instance holds only its own business token, which reaches no other client's account.
- Every event reaching the instance comes through the management endpoint with `mgmt_bearer_token`, and is accepted only for the instance's own phone number id and account id.
- Downloaded media stays in the client's own storage; nothing is kept by Mgmt. A file is stored only when its bytes match its declared type, and is opened only through a 5-minute signed address.
- Received files are personal data: they live as long as their message (f-048), and f-046 registers `whatsapp/media/` with f-009 `register_personal_data`, found through the messages of the person's contact, erase mode `delete`, so erasure deletes them.

## 6. Text and languages

The first-reply notice and the templates in the five languages; replies in the customer's language (f-048).

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (erasing received files); [[[default:anvil-docs/external-resources/http-apis/making-http-requests/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/making-http-requests/quickstart.md) (calling Meta's Graph API); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/authentication]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/authentication.md) (events arrive with a bearer token); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md).
- **Built from:** [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md); [[[default:shared-features/shared-f-046/shared-f-046-schema]]](C:/dev/project-library-global/shared-features/shared-f-046/shared-f-046-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-046/tests]]](C:/dev/project-library-global/shared-features/shared-f-046/tests.md).
- **Topics:** messages; outside services; security.
