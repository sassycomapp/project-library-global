---
title: "spec-mastertemplate-notification-system"
doc-id: "mb-387d1b6b"
updated: "2026-12-28"
type: specification
tags: ["messages", "screens"]
aliases: ["mb-387d1b6b"]
---
# `mastertemplate-notification-system` Spec — Notification Engine for Client Instances

**Status:** Accepted
**Lives in:** `master_template`, inherited by every client instance via the standing dependency
**Depends on:** [[[default:adr-global/adr-client-instance-architecture|Client Instance Architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md) ADR (Data Tables resolve per-instance; server modules and forms live only in `master_template`)
**Companion document:** [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-077/specification]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-077/specification.md) (the platform-tier sender, see §7)

---

## 1. Status

Built with master_template. `mb-5-mgmt` is built before launch, so the platform-inbound endpoint (§6) is in use from the first client.

---

## 2. Context

Every client instance needs a way to send notifications to its own members/customers — order updates, account alerts, announcements, transactional messages. Because of the five-app architecture, this cannot be built per-client: client instances contain no server modules or forms of their own ([[[default:adr-global/adr-client-instance-architecture|Client Instance Architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md) ADR). The entire notification system — schema, dispatch logic, and UI — must therefore live in `master_template` and be inherited automatically by every client instance, exactly like all other server logic and UI.

`app_tables` calls inside `master_template` server modules resolve to the calling client instance's own Data Tables (confirmed, Test A). This means one shared notification engine, written once, produces fully data-isolated results per client with no per-client code and no per-client deployment step.

This spec also reserves a second entry point (§6) so the same engine can receive notifications *from* Mybizz (via `mb-5-mgmt`) and render them through the identical in-app UI a client's own outbound notifications use — one rendering/delivery pipeline, two producers.

The original source design this spec is derived from (`Notification-System-Design.md`) targets a 50M-DAU, Kafka/Redis-backed system. That design is not appropriate at this platform's scale or on Anvil's infrastructure. §5.4 states explicitly what was kept and what was deliberately dropped, and why.

---

## 3. Scope

**In scope (v1):**
- In-app notification feed, per user, per client instance
- Email channel
- User-level preferences (per channel, per type, quiet hours, frequency caps)
- Idempotent sends (no duplicate delivery on retry)
- Delivery audit log
- Inbound endpoint to receive platform-origin notifications from `mb-5-mgmt`

**Out of scope (v1) — see §5.4 for rationale:**
- SMS, mobile push (FCM/APNs) — no mobile app exists yet; add as a channel later without schema changes
- True real-time push (WebSocket) — not natively available in Anvil; v1 uses polling (§8.5)
- Kafka, Redis, multi-region, fan-out strategy, priority-topic infrastructure — solving problems this platform does not have at its current or foreseeable scale

---

## 4. Architecture Overview

```
Client's own server logic (master_template)          mb-5-mgmt (Mgmt, future)
        │  send_notification()                                 │  HTTP POST (signed)
        ▼                                                       ▼
┌─────────────────────────────────────────────────────────────────┐
│  master_template: Notification Engine                            │
│                                                                    │
│   receive_platform_notification()  ◄──── inbound HTTP endpoint    │
│              │                                                    │
│              ▼                                                    │
│   notifications table (app_tables — resolves to calling instance) │
│              │                                                    │
│              ▼                                                    │
│   dispatch_notification()  [Background Task]                     │
│      ├─ checks user_preferences (channel/type/quiet hours/cap)    │
│      ├─ in-app: nothing further needed, row already visible       │
│      └─ email: calls send_email (f-018)                      │
│              │                                                    │
│              ▼                                                    │
│   delivery_logs table (audit trail, per instance)                │
└─────────────────────────────────────────────────────────────────┘
              │
              ▼
   In-app UI: bell + badge, feed, preferences center (§8)
```

Both producers — a client's own server code, and an inbound platform push — converge on the same `notifications` table and the same dispatch/UI code. They are distinguished only by the `source` field (§5.1). This is deliberate: one engine, one place to fix bugs, one UI to maintain.

---

## 5. Data Schema

All tables are Anvil Data Tables, defined in `blank_client_template` (App 3), so every client instance's App Server builds them from day one. Per the [[[default:adr-global/adr-client-instance-architecture|Client Instance Architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md) ADR, a later change only adds tables or nullable columns, and the release image carries it to every client instance.

### 5.1 `notifications`

| Column | Type | Notes |
|---|---|---|
| `user_id` | Link to Users table | The recipient within this client instance |
| `source` | Text | `'client'` (sent by this client to their own user) or `'platform'` (received from `mb-5-mgmt`) |
| `type` | Text | e.g. `order.shipped`, `account.alert`, `platform.announcement` |
| `priority` | Text | `transactional` \| `social` \| `marketing` — same three tiers as the original design, minus the Kafka topic mapping |
| `title` | Text | |
| `body` | Text | |
| `data` | Simple Object (dict) | Arbitrary structured payload, e.g. `{"orderId": "...", "url": "..."}` |
| `is_read` | Boolean | Default `False` |
| `created_at` | Date/Time | Default now |
| `expires_at` | Date/Time | Nullable |
| `idempotency_key` | Text, indexed | See §5.5 |
| `updated_at` | Date/Time | When the row was last changed |

### 5.2 `user_preferences`

| Column | Type | Notes |
|---|---|---|
| `user_id` | Link to Users table | |
| `channel` | Text | `inapp` \| `email` |
| `type` | Text | `transactional` \| `social` \| `marketing` |
| `enabled` | Boolean | Default `True` |
| `quiet_from` | Text (HH:MM) | Nullable |
| `quiet_to` | Text (HH:MM) | Nullable |
| `freq_cap` | Number | Max sends/day for this channel+type; `None` = unlimited |
| `created_at` | Date/Time | Default now |
| `updated_at` | Date/Time | When the row was last changed |

Composite uniqueness on (`user_id`, `channel`, `type`) enforced in application code — Anvil Data Tables do not enforce composite unique constraints natively.

### 5.3 `delivery_logs`

| Column | Type | Notes |
|---|---|---|
| `notification_id` | Link to `notifications` row | |
| `channel` | Text | `inapp` \| `email` |
| `status` | Text | `pending` \| `sent` \| `delivered` \| `failed` |
| `attempts` | Number | Default 0 |
| `error` | Text | Nullable |
| `created_at` | Date/Time | Default now |
| `updated_at` | Date/Time | When the row was last changed |

### 5.4 What was dropped from the source design, and why

| Dropped | Reason |
|---|---|
| `device_tokens` table, FCM/APNs dispatcher | No mobile app exists. Re-add this table and dispatcher unchanged if/when one ships — nothing else in this schema needs to change. |
| Kafka priority topics | Solves a queue-contention problem at 1M+ msg/sec. This platform's Background Tasks, called per-notification, do not have that contention problem at realistic client volumes. |
| Redis (caching, idempotency, rate limiting) | No Redis is available in Anvil without standing up an external service. The idempotency and preference-caching problems Redis solves are handled here with Data Table lookups instead — slower per-call, but adequate at this scale, and avoids taking on an external infrastructure dependency for v1. |
| WebSocket real-time server, fan-out strategy (push vs. pull for celebrity accounts) | Anvil has no general-purpose server-push mechanism to browser clients (confirmed against Anvil's own docs and community forum). There is no "celebrity account" fan-out problem on this platform. Real-time is handled by short-interval polling (§8.5) — sufficient for account/order-style notifications, not intended for chat-speed messaging. |
| Multi-region deployment | Single-region is sufficient at current and foreseeable scale. |

### 5.5 Idempotency

Before writing a notification, compute `idempotency_key = sha256(user_id + type + data['event_id'])` when `data` holds an `event_id`; a notification without one has an empty key and is never treated as a duplicate. The check for an existing `notifications` row with that key and the insert run together inside one `@tables.in_transaction` function, so two identical sends at the same moment leave exactly one row; Anvil retries a conflicting transaction. This replaces the source design's Redis-backed 24h-TTL key store with a direct Data Table check — correct behavior, no external dependency, acceptable at this platform's write volume.

---

## 6. Server API (`master_template` server modules)

Every callable carries `@require_role` for the five roles and acts only on the signed-in user's own rows.

```python
# server-only: never callable from the browser
def send_notification(user_id, type, priority, title, body, data=None, channels=('inapp',)):
    """Called by a client's own server-side logic (source='client').
    Checks idempotency and writes the notification in one transaction (§5.5),
    then launches dispatch_notification as a Background Task."""

def receive_platform_notification(id, texts, audience, link, expires_at):
    """Registered as the management action push_notification
    (register_management_action, shared-f-012), which checks the instance's
    bearer token. The arguments are id, texts (title and body per language),
    audience ('owners', or one user's email), link and expires_at. One
    notification with source='platform' is written for each recipient, in that
    user's language: every Owner, or the named user (the Owners when no user
    has that email). event_id is `id`, so the idempotency of §5.5
    applies. A platform notification is written with priority
    'transactional'; it is in-app only and user preferences do not hide it."""

@anvil.server.callable
@require_role('owner', 'manager', 'admin', 'staff', 'customer')
def get_notifications(cursor=None, limit=20):
    """Cursor-based pagination — WHERE created_at < cursor ORDER BY created_at
    DESC LIMIT :limit. Matches the source design's pagination fix (no offset
    pagination) exactly; the bug it prevents is not scale-dependent."""

@anvil.server.callable
@require_role('owner', 'manager', 'admin', 'staff', 'customer')
def get_unread_count():
    """Backs the bell badge. A direct count query — at this platform's per-user
    notification volume, this does not need the source design's Redis
    INCR/DEL pattern."""

@anvil.server.callable
@require_role('owner', 'manager', 'admin', 'staff', 'customer')
def mark_read(notification_id): ...

@anvil.server.callable
@require_role('owner', 'manager', 'admin', 'staff', 'customer')
def mark_all_read(): ...

@anvil.server.callable
@require_role('owner', 'manager', 'admin', 'staff', 'customer')
def update_preferences(channel, type, enabled, quiet_from=None, quiet_to=None, freq_cap=None):
    """Upserts a user_preferences row."""
```

### Background Tasks

```python
@anvil.server.background_task
def dispatch_notification(notification_id):
    """Reads the notification, checks user_preferences (enabled, quiet hours,
    frequency cap) before each channel send — server-side enforcement only,
    matching the source design's failure-pattern lesson on quiet hours never
    being trusted client-side. Writes one delivery_logs row per channel
    attempted. Client instances run on the Anvil App Server, where
    background tasks have no runtime cap (§9.1)."""
```

---

## 7. Relationship to `mb-5-mgmt`

This engine does not call out to `mb-5-mgmt` — it only exposes `receive_platform_notification` as a passive inbound endpoint. All outbound logic (who to send to, retry-on-failure, send audit) lives in `mb-5-mgmt` and is specified in the companion document. This keeps the isolation boundary intact: `master_template` never needs visibility into other clients, and the only thing crossing the boundary is an authenticated HTTP call in one direction.

---

## 8. UI Design — Essential Elements

Anvil components map onto the source design's five frontend components closely enough to reuse the same names.

### 8.1 Bell Icon + Badge
- An `IconButton` with a `Badge` showing `get_unread_count()`.
- Refreshed on a `Timer` component (see §8.5), and on `form_show` of any form containing the bell.
- Click opens the notification feed panel/form.

### 8.2 Notification Feed
- A `RepeatingPanel` bound to `get_notifications(cursor)`, rendering a `NotificationCard` template component per row (title, body preview, relative timestamp, read/unread state).
- "Load more" button at the bottom calls `get_notifications` again with the last-seen `created_at` as cursor — no infinite-scroll library needed at this data volume; a manual "Load more" is sufficient and simpler to build correctly.

### 8.3 Toast / Alert
- Anvil already provides a native equivalent: the theme's Snackbar, `m3.Snackbar(message).show()`. No custom component is needed.
- Suppress toasts for `priority == 'marketing'`, matching the source design's rule — only `transactional` and `social` priority notifications toast; everything else appears in the feed only.

### 8.4 Preferences Center
- A settings `Form` listing each (`channel`, `type`) pair as a `Checkbox`, plus `TextBox` fields for quiet hours.
- Optimistic update: flip the UI state immediately on toggle, call `update_preferences` in the background, revert the toggle and show an error Snackbar on failure — same pattern as the source design's rollback logic.

### 8.5 "Real-time" via Polling
- A `Timer` component (interval: 30–60s, tunable) on any form with a bell icon calls `get_unread_count()` and refreshes the badge.
- This is a deliberate, explicit substitution for the source design's WebSocket layer — see §5.4. It is not real-time in the sub-second sense; it is adequate for the notification types in scope (§3). If a future requirement needs true real-time (e.g. live chat), that is a distinct system and should not be retrofitted onto this one — flag as a new spec if it arises.

---

## 9. Dependencies

1. **Platform.** Every client instance runs on its own Anvil App Server, which runs background tasks with no runtime cap and Scheduled Tasks ([[[default:specifications-global/spec-client-instance-hosting|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md)).
2. **Platform auth token.** The management endpoint checks every call from `mb-5-mgmt` ([[[default:shared-features/shared-f-012/specification]]](C:/dev/project-library-global/shared-features/shared-f-012/specification.md) section 1.1).
3. **Email.** Email notifications are sent through Amazon SES ([[[default:adr-global/adr-amazon-ses-email-and-crm|Amazon SES for Email; CRM Built In]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md)).

---

## 10. Related Documents

| Document | Relationship |
|---|---|
| [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-077/specification]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-077/specification.md) | The platform-tier sender of `push_notification` |
| [[[default:adr-global/adr-client-instance-architecture\|Client Instance Architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md) | Basis for the app_tables-resolves-per-instance guarantee this design depends on |
| [[[default:adr-global/adr-client-instance-readme-five-app-system\|Client Instance Readme Five App System]]](C:/dev/project-library-global/adr-global/adr-client-instance-readme-five-app-system.md) | Governs where this code may and may not live |
| `Notification-System-Design.md` | Source design this spec derives from; §5.4 documents deviations |

## Links

- **Governs:** [[[default:adr-global/adr-client-instance-architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md) (per-instance tables); [[[default:adr-global/adr-amazon-ses-email-and-crm]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md) (email delivery); [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (the screens).
- **Uses:** [[[default:shared-features/shared-f-012/specification]]](C:/dev/project-library-global/shared-features/shared-f-012/specification.md) (the management app link); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (scheduled tasks on instances); [[[default:anvil-docs/data-tables/data-tables-in-code]]](C:/dev/project-library-global/anvil-docs/data-tables/data-tables-in-code.md) (the notification tables); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (delivery tasks); [[[default:anvil-docs/client/adding-ui-elements/alerts-and-notifications]]](C:/dev/project-library-global/anvil-docs/client/adding-ui-elements/alerts-and-notifications.md) (toasts); [[[default:anvil-docs/client/forms/forms-as-components]]](C:/dev/project-library-global/anvil-docs/client/forms/forms-as-components.md) (bell and feed components).
- **Topics:** messages; screens.
