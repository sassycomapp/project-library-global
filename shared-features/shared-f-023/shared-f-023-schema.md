---
title: "shared-f-023-schema"
updated: "2026-12-28"
doc-id: "mb-74557b68"
type: feature
tags: ["database", "AI and voice"]
aliases: ["mb-74557b68"]
---
# shared-f-023 — Schema

f-023 owns no table. It adds three columns to `users` (f-001 schema) and reads `natural_voice_name` (f-004); its calls are recorded in `ai_usage` (f-022).

| Table | Column | Type | Notes |
|---|---|---|---|
| `users` | `voice_answers` | string | `text` / `voice` / `both`, default `both` (rule 4) |
| `users` | `briefing_on` | bool | Default true (rule 11) |
| `users` | `last_briefing_at` | datetime | The last briefing offered, for "new leads since" |

## Links

- **Uses:** [[[default:shared-features/shared-f-001/shared-f-001-schema]]](C:/dev/project-library-global/shared-features/shared-f-001/shared-f-001-schema.md) (the users columns added); [[[default:shared-features/shared-f-004/shared-f-004-schema]]](C:/dev/project-library-global/shared-features/shared-f-004/shared-f-004-schema.md) (natural_voice_name); [[[default:shared-features/shared-f-022/shared-f-022-schema]]](C:/dev/project-library-global/shared-features/shared-f-022/shared-f-022-schema.md) (calls recorded in ai_usage).
- **Built from:** [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md).
- **Topics:** database; AI and voice.
