---
title: "shared-f-023-schema"
updated: "2026-12-18"
doc-id: "mb-74557b68"
---
# shared-f-023 — Schema

f-023 owns no table. It adds three columns to `users` (f-001 schema) and reads `natural_voice_name` (f-004); its calls are recorded in `ai_usage` (f-022).

| Table | Column | Type | Notes |
|---|---|---|---|
| `users` | `voice_answers` | string | `text` / `voice` / `both`, default `both` (rule 4) |
| `users` | `briefing_on` | bool | Default true (rule 11) |
| `users` | `last_briefing_at` | datetime | The last briefing offered, for "new leads since" |
