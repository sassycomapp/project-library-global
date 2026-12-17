---
title: "shared-f-012-scope"
updated: "2026-12-17"
doc-id: "mb-0705f7a7"
---
# shared-f-012 — Scope

## Rules

1. Every instance exposes the management endpoints, pushes events without waiting, and sends the heartbeat every 15 minutes, as [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md) sets out; Mgmt's side is in its own features (`mb-5-mgmt` f-070 to f-080; [[[mb-5-mgmt-project-library:docs-local/mb-5-mgmt-concept]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/docs-local/mb-5-mgmt-concept.md)).
