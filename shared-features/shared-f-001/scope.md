---
title: "shared-f-001-scope"
updated: "2026-12-17"
doc-id: "mb-cac8704c"
---
# shared-f-001 — Scope

## Rules

1. The Owner account is created by Mgmt's New client action (`mb-5-mgmt` f-071), with a welcome email holding a link to set a password; no password is ever emailed.
2. The time of the last user session is reported to Mgmt in the heartbeat as `last_active` ([[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md)).
