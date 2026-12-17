---
title: "shared-f-008-scope"
updated: "2026-12-17"
doc-id: "mb-e89a0d33"
---
# shared-f-008 — Scope

## Rules

1. The client's R2 bucket and its token are created by Mgmt at New client (`mb-5-mgmt` f-071).
2. The nightly copy is checked by Mgmt every day for arrival, date and size, and the restore drill runs monthly on the test client instance (`mb-5-mgmt` f-073; [[[default:specifications-global/spec-observability]]](C:/dev/project-library-global/specifications-global/spec-observability.md) section 4).
3. The client's exit and data handover are run by Mgmt (`mb-5-mgmt` f-071).
