---
title: "shared-f-018-scope"
updated: "2026-12-17"
doc-id: "mb-62fbcb00"
---
# shared-f-018 — Scope

## Rules

1. Each client's SES tenant, domain identity, scoped keys and DNS records are created by Mgmt at New client ([[[default:adr-global/adr-amazon-ses-email-and-crm]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md); `mb-5-mgmt` f-071).
2. Each client's bounce and complaint rates are read by Mgmt against the fair-use limits (`mb-5-mgmt` f-075).
