---
title: "spheres-list"
doc-id: "mb-b21e3727"
updated: "2026-12-09"
---
spheres I nominate, each named by its nature:

1. **Architectural decisions (ADRs):** which decisions are cross-project and belong in `project-library-global/adr-global`, which are specific to one application, and what separates a decision from a specification.
2. **Specifications:** which specifications are global and which belong to an application, and where each specification lives.
3. **Requirements documents (BRD, PRD, SRS):** which requirements are global and which are local to one application, and how each one traces to the decisions and specifications above.
4. **Statutory basis and justification:** whether each cited legal or tax basis is correct and whether each justification follows from it. This is the sphere you described as verifying the justification register.
5. **Provider conformance:** whether the system requirements match Stripe's, Stripe Tax's, Anvil's, Hetzner's and Cloudflare R2's own published standards.
6. **Data placement:** which data is defined in a specification and which belongs in an application's code repository. This sphere specifies only. It does not write to any `anvil.yaml`.
7. **Retired providers:** removing PayPal and Paystack from all application documentation.
8. **Business-level finance:** Mybizz-Live's own finance and billing (including Paddle for subscriptions), which belongs in `data-mybizz-mgt\business`, not in application documents.
9. **Realignment of existing PDLF outputs:** the work already produced for mb-3-cs through Step 22, which must be brought onto the new model. This is a development-adjacent sphere and stays separate from the documentation spheres above.
10. **Document hygiene:** naming, stray metadata, and the rename map, handled case by case as you directed.
