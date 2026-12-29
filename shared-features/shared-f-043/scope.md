---
title: "shared-f-043-scope"
updated: "2026-12-28"
doc-id: "mb-01bb7b0a"
type: feature
tags: ["AI and voice", "messages"]
aliases: ["mb-01bb7b0a"]
---
# shared-f-043 — Scope

## Purpose

Holds what the client has approved for the AI and the team to say: the business profile, the services, FAQs and saved replies. Every factual claim the front desk makes comes from here, and every new answer the client approves can be kept for next time with one click.

## Parts

- .1 The knowledge pack
- .2 FAQs
- .3 Saved replies

## Rules

1. The AI's knowledge for an enquiry is assembled only from the client's approved records: the business profile's description, audience, tone, signature and prohibited claims (f-004), the active services with their "from" prices, delivery expectations, ideal client and qualifying questions (f-031), the approved FAQs and saved replies, and the free times of the calendar (f-031). Nothing else, and no free text from outside them, reaches the AI as fact.
2. Every draft is checked from its own text, independently of the AI: an amount, percentage, number, date or time not found in the pack, or a guarantee or certainty word from Mybizz's default list or the client's own prohibited claims, marks it for the team, and it is never sent without approval (f-049). The AI's own report can only add that mark, never remove it.
3. An FAQ is a question and its answer. It is `draft` until the Owner or a Manager approves it, then `approved`, and `archived` when withdrawn. Only approved FAQs reach the AI or the team's lists.
4. A saved reply is a titled, approved message for reuse, with placeholders such as the customer's first name, filled when inserted. The same approval applies.
5. When a customer's question is not answered by the pack, the drafted answer is approved or edited by a team member as usual; the approval offers "Save to FAQs", which saves the question and the approved answer as an approved FAQ in one click.
6. The `faq` assist (f-022) drafts FAQs from the profile and services; its results are saved as drafts for approval.
7. FAQs and saved replies are written in the business language; the AI answers the customer in the customer's language from them (f-048).
8. The Owner and Managers approve, edit and archive, except that any team member who approved a reply saves it as an approved FAQ (rule 5); Admin and Staff propose drafts and use approved items.

## Limits

- A structured profile only: no search across document libraries, websites or uploaded files. At most 500 FAQs and 200 saved replies, each answer or body at most 2,000 characters.

## Depends on

- f-004 business profile; f-001 roles; f-015 sample data; f-022 AI and assists; f-031 services and free times; f-048 enquiry handling; f-049 approval.

## Links

- **Governs:** [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (decision 17).
- **Uses:** [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (business profile); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (roles); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample data); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (AI and assists); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (services and free times); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (enquiry handling); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md) (approval).
- **Tested by:** [[[default:shared-features/shared-f-043/tests]]](C:/dev/project-library-global/shared-features/shared-f-043/tests.md).
- **Topics:** AI and voice; messages.
