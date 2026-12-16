---
title: "clause-builder-redesign"
updated: "2026-12-16"
doc-id: "mb-120fa4ee"
---
# Clause Builder redesign

**Amend the Clause Builder.** The Clause Builder is a custom component designed once in `project-library-global`; each application builds it, with its own adaptation written in its project library (scope in `docs-local`, specification in `specifications-local`). The approved design (2026-11-25) replaces the policy tables of Mybizz-CS (`privacy_policy`, `t_and_c`, `cookie_policy`) and Mybizz-Ecom (`returns_policy`, `delivery_policy`) with three tables.

- **Design:**
  - `policies`: one row per policy (name, version, published date, page address, active).
  - `policy_clauses`: one row per clause of the client's policies (policy link, category, title, clause text, sort order, active, `feature_key` for cookie clauses tied to maps, video or payments).
  - `clause_library`: Mybizz's suggested clauses, read-only to the client, updated by Mybizz releases.
  - Every policy is shown in one display form (`PolicyPage`), one policy at a time. The client names a policy, then picks suggested clauses (each pick is copied into the client's policy) or writes its own. Every clause can be edited, switched off, reordered or deleted. Mybizz suggests; the client decides. Policies are optional.
  - Onboarding requires only the switch by which the client acknowledges responsibility for the business's policies. No policy has to be published before go-live. The footer and consent links show only published policies.
  - Publishing raises the policy's version and keeps a copy at `legal/{policy}/v{version}.html` in R2; consent records (kept 7 years) point to the version. Mybizz-Ecom's returns and delivery policies are seeded suggestions.
- **Changes:**
  1. `project-library-global/docs-platform/authoritative-schema.md` sections 8.6 to 8.8 and mb-3-cs `schema-migration-log.md`: the three tables replace the Mybizz-CS policy tables.
  2. `authoritative-schema.md` sections 26.1 and 26.2 and `mb-4-ecom-schema-scope.md`: the same three tables, also replacing `returns_policy` and `delivery_policy`.
  3. `specifications-global/spec-legal-documents-and-consent.md` and `adr-global/adr-legal-policy-responsibility-acknowledgement-and-clause-builder-architecture.md`: the design above.
  4. The rule that policies are published before go-live is removed from the legal spec, `pol-common-aspects-for-mybizz-anvil-applications.md`, `test-suite/ts-conformance-checks.md`, ticket 40, `GLOSSARY.md` and both design documents.
  5. Screen requirements: `ClauseBuilder`, `PolicyEditorForm`; `PrivacyPolicyPage`, `TermsConditionsPage` and `CookiePolicyPage` become one `PolicyPage`; `FooterComponent` shows only published policies. `custom-component-requirements-matrix.md`, `DESIGN.md`, the SRS, ticket 12, `mb-3-cs-architecture-reference.md` and `adr-local/adr-schema-scope-reduction.md` follow the new tables.
- **Why it waits:** a design change across three repositories that needs its own session. It is done before the mb-3-cs re-run from Step 12 (`mb-3-cs-project-library/planned-work/rerun-from-step-12.md`), because Step 12 reads these documents.
- **Released by:** David opening the session for it.
