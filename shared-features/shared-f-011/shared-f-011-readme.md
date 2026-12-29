---
title: "shared-f-011-readme"
updated: "2026-12-28"
doc-id: "mb-fae281fd"
type: feature
tags: ["hosting", "documents"]
aliases: ["mb-fae281fd"]
---
# shared-f-011 — Readme

The feature's name, number, parts and the products that use each part are in [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md).

## Decisions of this feature

- [[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md): containers and the database service raised as load grows.

## Platform documents this feature relies on

- [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md): the platform, container, database, releases, provisioning, resilience, cost and the dedicated server; the design of f-011.
- [[[default:adr-global/adr-client-instance-architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md): one instance and one database per client.
- [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md): the per-client limits.
- [[[default:adr-global/adr-tiers-model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md): the Enterprise plan as sold.
- [[[default:specifications-global/spec-deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md): release, rollback, backup and failure procedures.

## Links

- **Governs:** [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (the design of the feature); [[[default:adr-global/adr-client-instance-architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md) (one instance and database per client); [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (the per-client limits); [[[default:adr-global/adr-tiers-model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md) (the Enterprise plan as sold); [[[default:specifications-global/spec-deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md) (release, rollback, backup and failure).
- **Uses:** [[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md) (the feature's rules); [[[default:shared-features/shared-f-011/specification]]](C:/dev/project-library-global/shared-features/shared-f-011/specification.md) (how the feature works).
- **Topics:** hosting; documents.
