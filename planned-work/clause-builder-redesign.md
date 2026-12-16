---
title: "clause-builder-redesign"
updated: "2026-12-16"
doc-id: "mb-120fa4ee"
---
# Clause Builder redesign

**Amend the Clause Builder.** The Clause Builder is part of the shared feature f-026, designed once in `shared-features/shared-f-026/`; a product's additions go in its `features/{slug}-f-026-a/` folder (`docstd-feature-organisation`). The approved design (2026-11-25) replaces the policy tables of Mybizz-CS (`privacy_policy`, `t_and_c`, `cookie_policy`) and Mybizz-Ecom (`returns_policy`, `delivery_policy`) with three tables.

- **Design:**
  - `policies`: one row per policy (name, version, published date, page address, active).
  - `policy_clauses`: one row per clause of the client's policies (policy link, category, title, clause text, sort order, active, `feature_key` for cookie clauses tied to maps, video or payments).
  - `clause_library`: Mybizz's suggested clauses, read-only to the client, updated by Mybizz releases.
  - Every policy is shown in one display form (`PolicyPage`), one policy at a time. The client names a policy, then picks suggested clauses (each pick is copied into the client's policy) or writes its own. Every clause can be edited, switched off, reordered or deleted. Mybizz suggests; the client decides. Policies are optional.
  - Onboarding requires only the switch by which the client acknowledges responsibility for the business's policies. No policy has to be published before go-live. The footer and consent links show only published policies.
  - Publishing raises the policy's version and keeps a copy at `legal/{policy}/v{version}.html` in R2; consent records (kept 7 years) point to the version. Mybizz-Ecom's returns and delivery policies are seeded suggestions.
- **Changes:**
  1. `shared-features/shared-f-026/schema.md` and mb-3-cs `schema-migration-log.md`: the three tables replace the policy tables `privacy_policy`, `t_and_c` and `cookie_policy`.
  2. `mb-4-ecom-f-068/schema.md` in the mb-4-ecom library: `returns_policy` and `delivery_policy` are replaced by the same three tables.
  3. `shared-features/shared-f-026/specification.md` and `shared-features/shared-f-026/decisions/adr-legal-policy-responsibility-acknowledgement-and-clause-builder-architecture.md`: the design above.
  4. The rule that policies are published before go-live is removed from the legal spec, `pol-common-aspects-for-mybizz-anvil-applications.md`, `test-suite/ts-conformance-checks.md`, ticket 40, `GLOSSARY.md` and both design documents.
  5. Screens (written into f-026's `screens.md` by PDLF Step 22, `docstd-feature-scoping` section 2): `ClauseBuilder`, `PolicyEditorForm`; `PrivacyPolicyPage`, `TermsConditionsPage` and `CookiePolicyPage` become one `PolicyPage`; `FooterComponent` shows only published policies. `custom-component-requirements-matrix.md`, `DESIGN.md`, the SRS, ticket 12, `mb-3-cs-architecture-reference.md` and `adr-local/adr-schema-scope-reduction.md` follow the new tables.
- **Why it waits:** the design is approved and is applied when f-026 is scoped, in stage 3 of the scoping operation (`scoping-operation.md`); the mb-3-cs material it names is handled by the mb-3-cs rescoping in stage 1. This file is the design's only home until then, and is deleted once f-026 is scoped.
- **Released by:** f-026 reaching its turn in stage 3.
