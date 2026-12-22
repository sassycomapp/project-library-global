---
title: "shared-f-007-schema"
updated: "2026-12-22"
doc-id: "mb-338d1fc9"
---
# shared-f-007 — Schema

The table this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md). Tickets, their replies and feedback are held in Mgmt, in the tables of `mb-5-mgmt` f-078.

## `help_outbox`
Help messages waiting for Mgmt; a row is deleted once Mgmt accepts it (scope rule 4).

| Column | Type | Notes |
|---|---|---|
| `user` | link → users | The sender |
| `ticket_reference` | string | Empty for a new message; the ticket for a reply |
| `type` | string | `problem` / `feedback` |
| `subject` | string | |
| `message` | string | |
| `screenshot` | media | PNG or JPEG, at most 5 MB |
| `details` | simpleObject | The details of scope rule 2 |
| `request_id` | string | Made once per message, so Mgmt stores it once |
| `stops_business` | bool | |
| `attempts` | number | |
| `last_attempt_at` | datetime | |
| `created_at` | datetime | |
| `updated_at` | datetime | |
