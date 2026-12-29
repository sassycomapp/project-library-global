---
title: "adr-single-tenant-database-isolation-and-repository-hierarchy"
doc-id: "mb-1fa06cc0"
updated: "2026-12-28"
type: decision
tags: ["hosting", "database"]
aliases: ["mb-1fa06cc0"]
---

# Single-Tenant Database Isolation (App2 / App4) and Repository Hierarchy

## Status
Ratified

## Context
- `Mybizz-Live` operates multiple commercial projects (`Mybizz-CS`, `Mybizz-Ecom`, `Mybizz-FDA`) built on Anvil.works and hosted on Hetzner infrastructure.
- Shared governance must coexist with strict product packaging independence and complete isolation of each `Client`'s operational and financial data.

## Decision
1. **Repository & Application Hierarchy:**
   - `project-library-global` holds all cross-project specifications, ADRs, schema contracts, security policies, and financial governance common to all `Mybizz-Live` commercial projects; exists solely to govern `App1` development.
   - `App1` serves as the development environment for an individual commercial project, holding only project-specific design and standards extending `project-library-global`.
   - `App2` (Master-Template) is packaged as a self-contained, standalone dependency containing all executable server logic, UI forms, and schema contracts for a single commercial product, carrying zero `Client` or `Customer` data.
   - `App3` serves as the cloning master used to provision isolated `App4` instances from `App2`.
   - `App4` (Client Instance) operates as a dedicated, single-tenant production application hosted on Anvil Server / Hetzner with its own private PostgreSQL database, inheriting `App2` as a dependency with zero local code overrides (strictly non-multi-tenant).
   - `Mgmt` serves exclusively as `Mybizz-Live`'s internal management application (governing `Mybizz-Live` subscriptions via Paddle.com; outside `App4` financial ledger scope).
   - `Mybizz-FDA` operates as a Front Desk Assistant CRM variant and excludes trade and financial ledger modules.

## Authoritative Citations
- *EU GDPR (EU) 2016/679, Art. 25 & Art. 32* (Data Protection by Design and Default; technical isolation of controller and processor datasets).
- *UK Data Protection Act 2018* (Technical and organizational data security measures).
- *IFRS Conceptual Framework, Chapter 3* (Reporting entity boundary separation).

## Justification
- Physical PostgreSQL database isolation per `App4` instance eliminates cross-tenant data leakage (`IDOR` / tenant-filter defects), simplifies jurisdiction-specific backups and right-to-erasure compliance, and enables independent packaging of `App2` releases per commercial product.

## Links

- **Governs:** [[[default:adr-global/adr-dependency-based-not-multi-tenant]]](C:/dev/project-library-global/adr-global/adr-dependency-based-not-multi-tenant.md) (not multi-tenant); [[[default:adr-global/adr-client-instance-architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md) (what an instance holds).
- **Uses:** [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md) (the five apps); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (hosting each instance); [[[default:anvil-docs/deployment/dependencies]]](C:/dev/project-library-global/anvil-docs/deployment/dependencies.md) (App 2 as a dependency).
- **Topics:** hosting; database.
