---
title: "shared-f-010-schema"
updated: "2026-12-28"
doc-id: "mb-5e9557b1"
type: feature
tags: ["database", "screens"]
aliases: ["mb-5e9557b1"]
---
# shared-f-010 — Schema

f-010 owns no table. It uses these columns of another feature's table:

| Table | Column | Owner |
|---|---|---|
| `business_profile` | `palette`, `palette_updated_at` | f-004 |

The palettes' colour values are held in `m3-custom-theme`.

## Links

- **Uses:** [[[default:shared-features/shared-f-004/shared-f-004-schema]]](C:/dev/project-library-global/shared-features/shared-f-004/shared-f-004-schema.md) (the palette columns of business_profile).
- **Built from:** [[[default:shared-features/shared-f-010/scope]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md).
- **Topics:** database; screens.
