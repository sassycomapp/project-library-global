---
title: "shared-f-006-schema"
updated: "2026-12-28"
doc-id: "mb-f0716098"
type: feature
tags: ["database", "languages"]
aliases: ["mb-f0716098"]
---
# shared-f-006 — Schema

f-006 owns no table. It uses these columns of other features' tables:

| Table | Column | Owner |
|---|---|---|
| `users` | `language`, `tooltips_on` | f-001 |
| `business_profile` | `app_language` | f-004 |

The phrase files and the help catalogue are code in App 2 (spec-translation section 4; specification 1.4).

## Links

- **Uses:** [[[default:shared-features/shared-f-001/shared-f-001-schema]]](C:/dev/project-library-global/shared-features/shared-f-001/shared-f-001-schema.md) (the users columns); [[[default:shared-features/shared-f-004/shared-f-004-schema]]](C:/dev/project-library-global/shared-features/shared-f-004/shared-f-004-schema.md) (the business_profile column); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (where the phrase files live).
- **Built from:** [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md).
- **Topics:** database; languages.
