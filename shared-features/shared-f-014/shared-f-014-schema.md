---
title: "shared-f-014-schema"
updated: "2026-12-28"
doc-id: "mb-f0b0dab9"
type: feature
tags: ["database", "marketing"]
aliases: ["mb-f0b0dab9"]
---
# shared-f-014 — Schema

f-014 owns no table. It uses:

| Table | Column or key | Owner |
|---|---|---|
| `users` | `is_demo_visitor` | f-001 |
| `config` | `demo_mode` | f-004 |
| `rate_limits` | `demo:{email}`, `demo_ip:{address}` | f-009 |

## Links

- **Uses:** [[[default:shared-features/shared-f-001/shared-f-001-schema]]](C:/dev/project-library-global/shared-features/shared-f-001/shared-f-001-schema.md) (is_demo_visitor); [[[default:shared-features/shared-f-004/shared-f-004-schema]]](C:/dev/project-library-global/shared-features/shared-f-004/shared-f-004-schema.md) (the demo_mode key); [[[default:shared-features/shared-f-009/shared-f-009-schema]]](C:/dev/project-library-global/shared-features/shared-f-009/shared-f-009-schema.md) (rate limit identifiers).
- **Built from:** [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md).
- **Topics:** database; marketing.
