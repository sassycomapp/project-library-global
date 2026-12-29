---
title: "shared-f-026-scope"
doc-id: "mb-48f56d2b"
updated: "2026-12-28"
type: feature
tags: ["personal data and law", "website pages", "documents"]
aliases: ["mb-48f56d2b"]
---
# shared-f-026 — Scope

## Purpose

Lets each client write and publish its own policies from Mybizz's suggested clauses, records that the client is responsible for them, records every acceptance and cookie choice with the exact version shown, and asks visitors for cookie consent in the way the law expects.

## Parts

| Part | Name | Holds |
|---|---|---|
| f-026.1 | Clause Builder | The client's policies and clauses, Mybizz's suggested clauses, publishing, versions and kept copies, the public policy pages |
| f-026.2 | Legal acknowledgement | The Owner's recorded acknowledgement of responsibility for the business's policies, at onboarding |
| f-026.3 | Consent records | Acceptance of the Terms and the Privacy Policy at every agreement, notices shown on forms, every cookie choice |
| f-026.4 | Cookie banner | The banner, the consent cookie and embedded content held back until consent |

## Rules

### f-026.1 Clause Builder

1. The client's policies are its own. Mybizz suggests clauses; the client decides. A policy is optional, and no policy has to be published before the instance goes live.
2. The Owner or a Manager creates a policy by naming it, or by choosing one of the product's standard policies: the Privacy Policy and the Terms and Conditions in every product, the Cookie Policy in every product with the cookie banner (f-026.4), and the policies each product adds (for example the Returns Policy and the Delivery Policy of Mybizz-Ecom).
3. Clauses are picked from Mybizz's suggested clauses, each pick copied into the client's policy, or written by the client. Every clause can be edited, switched off, reordered or deleted.
4. Mybizz's suggested clauses are read-only to the client, exist in the five languages, and are updated by Mybizz releases; an update never changes a clause already copied into a client's policy. When a value a suggestion fills changes after its policy is published, the Owner and Managers are alerted to review the policy.
5. When a feature that sets cookies is switched on, the Clause Builder suggests the matching Cookie Policy clause; the client decides whether to add it.
6. Publishing a policy raises its version by one, shows the published text on its public page at once, and keeps a copy of that exact text for the life of the client's data. Editing a published policy changes nothing public until it is published again.
7. Every published policy has its own public page, linked from the footer of every public page; only published policies are linked anywhere.

### f-026.2 Legal acknowledgement

8. During onboarding the Owner switches on the acknowledgement that the business alone is responsible for its policies and its legal obligations, on a screen that also states what Mybizz holds about the business in its management application (f-012) and that the business's operational data stays in its own instance. The acknowledgement is recorded once, with the Owner and the time, in the instance and in Mgmt, and is never reversed.

### f-026.3 Consent records

9. At every point where a customer enters an agreement with the business, the customer ticks one box, never ticked in advance, accepting the published Terms and Conditions and confirming the published Privacy Policy has been read; the agreement does not proceed without it. Where neither is published, no box shows.
10. A new published version of either is accepted at the customer's next agreement or next customer-portal sign-in.
11. Every form that collects personal details links the published Privacy Policy beside its submit button and records that it was shown.
12. Every acceptance, every notice shown and every cookie choice is recorded with the policy, the choice, the version and the time. A cookie record holds no name, email address or IP address. Cookie records are kept 2 years and acceptance records 7 years, also after the person's erasure.

### f-026.4 Cookie banner

13. A public site sets only the cookies and storage it needs to work until the visitor chooses. The first visit shows a banner with Accept all, Refuse all and More info, equally visible and each one click; closing it, scrolling or browsing on is never consent, and nothing is ticked in advance.
14. Embedded maps and videos load only after acceptance, or one item at a time with its Load button.
15. A Cookie settings link in the footer of every public page opens the banner again. The choice lasts 12 months, and is asked again after 12 months or when a new Cookie Policy version is published.
16. Every cookie a site can set comes from a feature Mybizz built, is listed in the product's cookie register, and has a suggested Cookie Policy clause before the feature is released. Mybizz's help videos set no cookie.

### All parts

17. Every screen, suggested clause, banner and notice exists in the five languages. A client's policies are written in the business language and shown in it (f-006).

## Limits

- Mybizz gives no legal advice and never checks a client's policies.
- Mybizz's own terms with its clients are not part of f-026.

## Depends on

- f-003 onboarding; f-004 business profile; f-005 alerts; f-006 languages; f-008 the private bucket and the nightly history task; f-009 personal data; f-012 Mgmt; f-016 contacts; f-022 the `terms_explained` assist; f-025 portal sign-in; f-027 public pages and footer.

## Links

- **Governs:** [[[default:shared-features/shared-f-026/decisions/adr-legal-policy-responsibility-acknowledgement-and-clause-builder-architecture]]](C:/dev/project-library-global/shared-features/shared-f-026/decisions/adr-legal-policy-responsibility-acknowledgement-and-clause-builder-architecture.md) (the client owns its policies).
- **Uses:** [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (onboarding); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (business profile); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (alerts); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md) (languages); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (private bucket and nightly history task); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (personal data); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (Mgmt); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (contacts); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (the terms_explained assist); [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md) (portal sign-in); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) (public pages and footer).
- **Tested by:** [[[default:shared-features/shared-f-026/tests]]](C:/dev/project-library-global/shared-features/shared-f-026/tests.md).
- **Topics:** personal data and law; website pages; documents.
