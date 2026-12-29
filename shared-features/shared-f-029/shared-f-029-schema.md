---
title: "shared-f-029-schema"
updated: "2026-12-28"
doc-id: "mb-ad810e9c"
type: feature
tags: ["database", "media"]
aliases: ["mb-ad810e9c"]
---
# shared-f-029 — Schema

f-029 owns no table of its own. The media library is the `files` rows of `kind` `image` in [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md), whose columns `kind`, `alt_text`, `decorative`, `thumbnail`, `width`, `height`, `bytes` and `uploaded_by` serve it.

## Links

- **Governs:** [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules and column types of every table); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (who may read and write a new table).
- **Uses:** [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (tables closed to client code).
- **Built from:** [[[default:shared-features/shared-f-029/scope]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md).
- **Topics:** database; media.
