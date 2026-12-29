---
title: "shared-f-022-schema"
updated: "2026-12-28"
doc-id: "mb-513030ae"
type: feature
tags: ["database", "AI and voice"]
aliases: ["mb-513030ae"]
---
# shared-f-022 — Schema

The tables this feature owns. Every table follows the rules and column types of [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md).

## `ai_usage`
Every AI call (rule 1); no prompt or answer is stored; rows deleted after 90 days.

| Column | Type | Values / notes |
|---|---|---|
| `purpose` | string | A registered assist or server task, e.g. `front_desk_draft` / `followup` / `blog_draft` / `customer_sentiment` |
| `provider` | string | `mybizz` (Mgmt's gateway) / `openrouter` (the client's own key) |
| `model` | string | |
| `input_tokens` | number | |
| `output_tokens` | number | |
| `cost` | number | OpenRouter calls only: the call's cost as OpenRouter reports it, in US dollars, the currency of the ceiling |
| `outcome` | string | `ok` / `invalid_output` / `provider_error` / `capped` / `rate_limited` / `restricted` |
| `created_at` | datetime | |

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code).
- **Built from:** [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md).
- **Topics:** database; AI and voice.
