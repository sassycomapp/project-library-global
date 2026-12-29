---
title: "adr-common-and-trade-modules"
updated: "2026-12-28"
doc-id: "mb-c2b32ea0"
type: decision
tags: ["PDLF", "documents"]
aliases: ["mb-c2b32ea0"]
---

# Common and Trade Modules in Every Mybizz Application

## Status
Ratified

## Context
- Every Mybizz application serves one kind of client: consultants and service businesses (Mybizz-CS), shops (Mybizz-Ecom), subscription businesses (Mybizz-Subs), front-desk answering (Mybizz Front Desk Assistant).
- Much of each application is the same in all of them: sign-in and roles, settings, the dashboard, customers, email, help and the management connection. Invoicing, accounts reports and the customer portal are the same in the platform applications (Mybizz-Subs, Mybizz-CS, Mybizz-Ecom). The front desk features (f-043 to f-049) are in every application. The rest belongs to one kind of client only.
- Every shared feature is designed once in `project-library-global`, and each application builds its own instance of it. No application takes design or code from another.
- A global design that mixes the two parts cannot serve every application.

## Decision
1. **Two parts.** Every Mybizz application is a common part and a trade part:
   - **Common:** what every Mybizz application needs, the same way.
   - **Trade:** what one kind of client needs.
2. **One direction.** The trade part may use the common part. The common part never uses the trade part:
   - no common package imports a trade package;
   - no common table holds a link to a trade table.
3. **Marking.** Every feature, table, term and decision of an application is marked common or trade when it is designed: PDLF Steps 12, 15 and 16 make and record the marking in the design doc, each feature's `{folder}-schema.md`, the glossary and each ADR.
4. **Judgement calls.** A feature every Mybizz application needs is marked common even when it reads trade data. The project records such a case in its own ADR, and the trade tables it reads are the trade part's plug-in point in the feature's global design.
5. **Global design.** Every item marked common is designed in `project-library-global` and built by each application from that design. No application's code is lifted into another application.

## Consequences
- Every review reports a common item that uses a trade item as a finding.
- Each global design is written once, and every application builds from designs that already exist.

## Related
- [[[default:adr-global/adr-shared-selling-module]]](C:/dev/project-library-global/adr-global/adr-shared-selling-module.md)
- [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md)

## Links

- **Governs:** [[[default:adr-global/adr-shared-selling-module]]](C:/dev/project-library-global/adr-global/adr-shared-selling-module.md) (one selling module); [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md) (the common aspects).
- **Uses:** [[[default:anvil-docs/client/client-code/modules]]](C:/dev/project-library-global/anvil-docs/client/client-code/modules.md) (packages and modules).
- **Topics:** PDLF; documents.
