---
title: "shared-f-009-schema"
updated: "2026-12-16"
doc-id: "mb-d6856dfc"
---
# shared-f-009 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `rate_limits`
Counters for rate limiting, sign-in lockout and the Vault lock.

| Column | Type | Notes |
|---|---|---|
| `identifier` | string | e.g. `signin:{email}`, `ip:{address}`, `vault:{user row id}` |
| `count` | number | Attempts in the current window |
| `reset_time` | datetime | When the counter or lock ends; for `vault:` 15 minutes after the 5th wrong code |
| `last_request` | datetime | |
| `created_at` | datetime | When the row was created |
| `updated_at` | datetime | When the row was last changed |
