---
title: "shared-f-002-scope"
updated: "2026-12-17"
doc-id: "mb-94a87ed8"
---
# shared-f-002 — Scope

## Rules

1. The Vault holds the instance's management bearer token and the event push token, written by Mgmt at New client (`mb-5-mgmt` f-071).
2. Every Vault access is pushed to Mgmt as an event ([[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md)).
