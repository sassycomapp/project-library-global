---
title: "shared-f-044-specification"
updated: "2026-12-28"
doc-id: "mb-7c74a872"
type: feature
tags: ["messages", "AI and voice", "security"]
aliases: ["mb-7c74a872"]
---
# shared-f-044 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Chat bubble and window (f-044.1)

1. Settings → Webchat (Owner, Manager) holds the `config` keys `webchat_enabled`, `webchat_position` (`right` / `left`), `webchat_greeting` (business language, at most 200 characters) and `webchat_anonymous_days` (f-004), and shows the code line of f-020 with the domains in `allowed_origins`.
2. `/_/api/embed.js` (f-020) reads `webchat_enabled` and the palette (f-010) with its configuration; when on, it adds a bubble in the chosen corner that opens an iframe of `/_/embed/chat`. f-044 registers `/_/embed/chat` as an embed path (`spec-client-instance-hosting` section 3), so its `frame-ancestors` lists `allowed_origins` instead of `'self'`.
3. `/_/embed/chat` is a small HTML page with its own script, served by an HTTP endpoint and not an Anvil form, so that nothing is stored in the browser before the first message (f-044-AT-06). On opening it shows:
   - the AI line (rule 2) and the client's greeting, in the window language (rule 3);
   - "See our Privacy Policy", linked to the published Privacy Policy (f-026), while one is published;
   - the conversation so far when the browser holds a session key.
4. While `account_state.public` is `closed` (f-012), the bubble is not shown.

### 1.2 Conversation (f-044.2)

1. The first message the visitor sends calls `POST /_/api/webchat/start`, which creates a `webchat_sessions` row and returns a 32-byte random session key; the page keeps the key in the frame's `localStorage` and the row keeps its SHA-256 hash. Nothing is stored in the browser before the visitor sends a message. The key is strictly necessary storage for the chat the visitor asked for, so it needs no consent; it is listed with the necessary storage of f-026 and named in its suggested Cookie Policy clause `webchat`.
2. `POST /_/api/webchat/send` (key, text) checks, in order:
   - `account_state.public` is not `closed`;
   - the text is 1 to 2,000 characters;
   - `check_rate("chat:" + HMAC-SHA-256 of the network address with encryption_key, 30, 1 hour)` and `check_rate("chat-session:" + session id, 60, 1 hour)` (f-009), and, for `start`, `check_rate("chat-start:" + the same hash, 10, 1 hour)`.
   A refused message returns the same answer as an accepted one and is not stored.
3. An accepted message is stored by f-048 as an `inbound` `messages` row, `channel` `webchat`, `thread_ref` the session id; f-048 combines a burst, matches the contact when one is known, and drafts the reply with f-043's pack (`audience` `public`).
4. f-049 decides the reply:
   - allowed to send: the reply is stored `sent` and shown in the chat;
   - waiting for approval: the chat shows "A team member will reply shortly" in the window language; once approved, the reply is shown in the chat and, when the session has a contact with an email address or phone number, also sent by email (f-018) or SMS (f-047), unless the contact is `do_not_contact`.
5. `GET /_/api/webchat/poll` (key, after) returns the new outbound messages. The page asks every 3 seconds while the window is open and the visitor active, every 15 seconds after 2 minutes without activity, and stops while the window is closed. Its own limit is `check_rate("chat-poll:" + session id, 30, 1 minute)` (f-009).
6. A session key unused for 30 days is refused; the next message starts a new conversation.

### 1.3 Contact details and follow-up (f-044.3)

1. After the first reply, and again before the "team member will reply" message, the chat shows a short form: name, and email address or phone number, with "See our Privacy Policy" (f-026 `record_notice`). The form can be skipped.
2. `POST /_/api/webchat/details` validates the email address or the phone number in E.164 form, and calls f-016 `create_lead` with `source` `webchat`, matching an existing contact as f-048 does. The session row is linked to the contact and the lead. No marketing consent is recorded.
3. The team sees the conversation in the inbox (f-048) with the session's origin and language. A team member's reply is stored as an outbound message of the session and shown in the chat; from then on `webchat_sessions.team_replied_at` is set and f-049 sends nothing in that session without approval.
4. The daily task `purge_anonymous_chats` deletes the sessions with no contact whose `last_activity_at` is older than `webchat_anonymous_days`, with their messages.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `save_webchat_settings` | Owner, Manager | Settings | Settings | `invalid_setting` |
| `reply_in_chat` | Team members | Session, text | Message | `session_closed` |
| `get_webchat_settings` | Owner, Manager | — | Settings and the domains | `not_allowed` |

HTTP endpoints, public: `/_/embed/chat`, `/_/api/webchat/start`, `/_/api/webchat/send`, `/_/api/webchat/poll`, `/_/api/webchat/details`. Server-only: the task `purge_anonymous_chats`.

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `webchat_sessions` | The endpoints, the inbox | `start`, `send`, `details`, `reply_in_chat`, the purge task |
| `messages` (f-048) | `poll`, the inbox | f-048, f-049, `reply_in_chat` |
| `config` webchat keys (f-004) | `embed.js`, `/_/embed/chat` | `save_webchat_settings` |

## 4. Integrations

None of its own; email and SMS follow-ups go through f-018 and f-047.

## 5. Security

- The chat frame is allowed only on the client's listed domains; the endpoints accept a request only with an `Origin` in `allowed_origins` or the instance's own address.
- Only the hash of the session key is stored; a key gives access to its own conversation only.
- Network addresses are never stored; rate limits use their keyed hash.
- Visitor text is untrusted: it is shown as text, never as HTML, and f-043's claim check applies to every reply.

## 6. Text and languages

The window's texts in the five languages (rule 3); the greeting in the business language; replies in the visitor's language (f-048).

## Links

- **Governs:** [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (embed paths and frame ancestors); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (closed state); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (replies by email); [[[default:shared-features/shared-f-047/scope]]](C:/dev/project-library-global/shared-features/shared-f-047/scope.md) (replies by SMS); [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md) (speech in the chat); [[[default:anvil-docs/how-to/serving-ui-from-http-routes]]](C:/dev/project-library-global/anvil-docs/how-to/serving-ui-from-http-routes.md) (the chat page served by an endpoint); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (webchat endpoints); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/security-cross-site]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/security-cross-site.md) (origin checks on the endpoints); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (purging anonymous chats); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md); [[[default:shared-features/shared-f-010/scope]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md); [[[default:shared-features/shared-f-043/scope]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md).
- **Built from:** [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md); [[[default:shared-features/shared-f-044/shared-f-044-schema]]](C:/dev/project-library-global/shared-features/shared-f-044/shared-f-044-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-044/tests]]](C:/dev/project-library-global/shared-features/shared-f-044/tests.md).
- **Topics:** messages; AI and voice; security.
