---
title: "shared-f-022-schema"
updated: "2026-12-16"
doc-id: "mb-513030ae"
---
# shared-f-022 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `ai_usage`
Every AI call (f-022). Platform applications report the totals to Mgmt; Mybizz-FDA shows them to the Owner against the monthly spending ceiling.

| Column | Type | Values / notes |
|---|---|---|
| `purpose` | string | The assist or task, e.g. `classify_draft` / `followup` / `webchat` / `transcribe` / `speech` / `blog_draft` |
| `practitioner` | string | `mybizz` (Mybizz's keys through Mgmt) / `openrouter` (the client's own key) / `groq` |
| `model` | string | |
| `input_tokens` | number | |
| `output_tokens` | number | |
| `cost` | number | Estimated, in minor units of USD as the practitioner prices it |
| `outcome` | string | `ok` / `invalid_output` / `practitioner_error` |
| `created_at` | datetime | |
