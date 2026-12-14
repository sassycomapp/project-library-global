---
title: "adr-common-and-trade-modules"
updated: "2026-12-14"
doc-id: "mb-c2b32ea0"
---

# Common and Trade Modules in Every Mybizz Application

## Status
Ratified

## Context
- Every Mybizz application serves one kind of client: consultants and service businesses (Mybizz-CS), shops (Mybizz-Ecom), subscription businesses (Mybizz-Subs), front-desk answering (Mybizz Front Desk Assistant).
- Much of each application is the same in all of them: sign-in and roles, settings, the dashboard, customers, invoicing, accounts reports, the customer portal, email, help and the management connection. The rest belongs to one kind of client only.
- The project template, `C:\dev\project-template`, is the starting point of every new project. It can carry only what is the same everywhere.
- Code that mixes the two parts cannot be lifted into the template without first being untangled.

## Decision
1. **Two parts.** Every Mybizz application is a common part and a trade part:
   - **Common:** what every Mybizz application needs, the same way.
   - **Trade:** what one kind of client needs.
2. **One direction.** The trade part may use the common part. The common part never uses the trade part:
   - no common package imports a trade package;
   - no common table holds a link to a trade table.
3. **Marking.** Every feature, table, term and decision of an application is marked common or trade when it is designed: PDLF Steps 12, 15 and 16 make and record the marking in the design doc, the schema scope file, the glossary and each ADR.
4. **Judgement calls.** A feature every Mybizz application needs is marked common even when it reads trade data. The project records such a case in its own ADR, and the trade tables it reads become the trade part's plug-in point when the feature is made general.
5. **Template stage.** When a project is finished, every item marked common that is not yet in the project template is made general and placed there, in separate common and trade packages, so the next project starts from it.

## Consequences
- Every review reports a common item that uses a trade item as a finding.
- The common part grows with each finished project, and each new project builds less.
- An application's code is organised into common and trade packages at the template stage, not during its first build, so a build in progress is not restructured.

## Related
- [[[default:adr-global/adr-shared-selling-module]]](C:/dev/project-library-global/adr-global/adr-shared-selling-module.md)
- [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md)
