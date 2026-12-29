---
title: "shared-f-011-scope"
updated: "2026-12-28"
doc-id: "mb-59fe6c12"
type: feature
tags: ["hosting"]
aliases: ["mb-59fe6c12"]
---
# shared-f-011 — Scope

## Purpose

Every client instance runs alone, in its own container with its own database, on servers Mybizz runs, so one client's load, fault or data never reaches another. A platform application client that is large all year takes the Enterprise plan and runs on a server of its own. The client installs, sizes and maintains nothing.

## Parts

| Part | Name | What it covers |
|---|---|---|
| f-011.1 | Hosting on a shared Mybizz application server | Rules 1 to 7 |
| f-011.2 | Enterprise hosting plan: a dedicated server | Rules 8 to 11 |

## Rules

### f-011.1 Hosting on a shared Mybizz application server

1. Each client instance runs in its own container on a Mybizz application server, with its own database and database user in Mybizz's managed PostgreSQL service, as [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) sections 1 to 4 set out. No two clients share a container, a database or a database user.
2. Every client instance of a product runs that product's one release image, and every release reaches every client instance through the staged rollout of section 6, with no custom features for any client.
3. Every application server runs the provisioning runner, which gives Mgmt only the functions of section 7 and reports each container's memory and data transfer and the server's disk (`mb-5-mgmt` f-071, f-072, f-074).
4. Containers and the database service are raised as load grows, never reduced automatically, and every resize is messaged and recorded ([[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md)).
5. Every shared resource carries the per-client limits of [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md).
6. Every response of a client instance carries the security headers of section 3, set by the web server in front of the container.
7. A failure of a container, a server, the database or a location is met as section 9 sets out, and no client data is held only on an application server.

### f-011.2 Enterprise hosting plan: a dedicated server

8. The Enterprise plan is offered on every platform application (Mybizz-CS, Mybizz-Subs, Mybizz-Ecom), never on an AI solution (decision 4; [[[default:adr-global/adr-tiers-model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md), Enterprise).
9. An Enterprise client's instance runs alone on a dedicated application server, with the container memory and database connections of adr-fair-use-limits for Enterprise, from the same release image and on the same release day as every other client instance of its product (section 12).
10. The dedicated server also runs the client's private test copy, holding the client's settings and catalogue and no personal data of the client's customers; the test copy takes payments only in the payment provider's test mode and sends email only to the client's team members (section 12).
11. Mgmt moves a client onto the dedicated server when the Enterprise plan starts, and back onto a shared server when the plan ends while the subscription continues; the client's database and address stay the same and no data is moved (`mb-5-mgmt` f-074).

## Limits

- Mgmt's own hosting, its server inventory and its actions are `mb-5-mgmt`'s (f-070 to f-081); Mgmt runs on Mybizz's Anvil account.
- The heartbeat and management endpoints are f-012's; storage, backups in the client's bucket and exit are f-008's; plan prices and billing are f-013's.

## Depends on

- f-008: the nightly copies a rebuild restores from.
- f-009: the registration of personal data, which decides what the test copy holds.
- f-012: the reports and endpoints Mgmt uses.
- f-013: the start and end of the Enterprise plan.

## Links

- **Governs:** [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (one container and database per client); [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (per-client limits); [[[default:adr-global/adr-tiers-model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md) (the Enterprise plan); [[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md) (raising containers and the database).
- **Uses:** [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (the nightly copies a rebuild restores from); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (personal data registration decides what a test copy holds); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (the reports and endpoints Mgmt uses); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md) (start and end of the Enterprise plan).
- **Tested by:** [[[default:shared-features/shared-f-011/tests]]](C:/dev/project-library-global/shared-features/shared-f-011/tests.md).
- **Topics:** hosting.
