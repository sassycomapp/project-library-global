---
title: "shared-f-008-readme"
updated: "2026-12-28"
doc-id: "mb-e2738c0c"
type: feature
tags: ["hosting", "documents"]
aliases: ["mb-e2738c0c"]
---
# shared-f-008 — Readme

The feature's name, number and the products that use it are in [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md).

## Decisions of this feature

- [[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md): each client's own bucket, locked copies, and leaving with the data.

## Platform documents this feature relies on

- [[[default:security-global/infrastructure/sec-backup-recovery-integrity]]](C:/dev/project-library-global/security-global/infrastructure/sec-backup-recovery-integrity.md): backup integrity and the restore drill.
- [[[default:specifications-global/spec-observability]]](C:/dev/project-library-global/specifications-global/spec-observability.md) section 4: the daily check of each client's copy.
- [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md): the client's data at exit.
- [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) decision 25: the bucket token is a platform credential.

## Links

- **Governs:** [[[default:security-global/infrastructure/sec-backup-recovery-integrity]]](C:/dev/project-library-global/security-global/infrastructure/sec-backup-recovery-integrity.md) (backup integrity and restore drill); [[[default:specifications-global/spec-observability]]](C:/dev/project-library-global/specifications-global/spec-observability.md) (the daily check of each copy); [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (the client's data at exit).
- **Uses:** [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (the feature's rules); [[[default:shared-features/shared-f-008/specification]]](C:/dev/project-library-global/shared-features/shared-f-008/specification.md) (how the feature works).
- **Topics:** hosting; documents.
