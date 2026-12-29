---
title: "shared-f-024-scope"
updated: "2026-12-28"
doc-id: "mb-f220b711"
type: feature
tags: ["website pages", "marketing", "personal data and law"]
aliases: ["mb-f220b711"]
---
# shared-f-024 — Scope

## Purpose

Customers rate and review the business after a visit, a class or a purchase; the client decides which reviews show on its website, and adds testimonials the business already has, so the website shows trust from the first day.

## Parts

| Part | Name | Holds |
|---|---|---|
| f-024.1 | Review requests and reviews | The request email, the review form, approval, the public reviews |
| f-024.2 | Testimonials and the homepage selection | Typed-in testimonials, the up to 10 shown on the homepage |

## Rules

### f-024.1 Review requests and reviews

1. Each product names the business events after which a customer is asked for a review, with a wait: Mybizz-CS a completed booking, and delivered work 3 days after delivery; Mybizz-Subs a completed class, and a membership 30 days after it starts; Mybizz-Ecom a delivered order (its adaptation). The Owner can switch review requests off.
2. A customer receives at most one review request in 30 days, never for a sample record, and never when the contact has `do_not_contact` (f-016) or the request would be suppressed (f-018).
3. The request email holds a personal link, valid for 60 days and usable once, to a form for a star rating from 1 to 5 and an optional comment. The form tells the reviewer that the rating and comment may be published with the reviewer's first name and the initial of the surname, and that the review can be deleted at any time in the customer portal; a signed-in Customer also finds it in the customer portal under My Reviews (f-025).
4. A submitted review waits for the client's decision and is not public until approved.
5. The Owner or a Manager approves or declines each review, for any reason; the client is responsible for following the review law of its own market (decision 32).
6. Approved reviews show on the public website with the reviewer's first name and the initial of the surname, the rating, the comment and the date, with the average rating of the approved reviews, and one fixed line on how reviews are collected: "Reviews are invited from customers after a booking or purchase, and are published at the business's discretion."
7. A Customer can delete the Customer's own review in the portal at any time.

### f-024.2 Testimonials and the homepage selection

8. The Owner or a Manager types in testimonials the business already has: name, text, an optional rating and an optional photo. A testimonial shows as provided by the business.
9. The Owner or a Manager chooses up to 10 approved reviews and testimonials together for the homepage, in a chosen order.

### Both parts

10. Sample reviews and testimonials never appear on the public website outside demo mode (f-015).
11. A review is part of the contact's timeline, and leaves with the contact's personal data on erasure (f-009, f-016).
12. Every screen, email and form exists in the five languages; a review shows in the language it was written in.

## Limits

- Product reviews tied to an order line, marked as a verified purchase, are Mybizz-Ecom's adaptation (`mb-4-ecom-f-024-a`, f-062).
- Public replies to reviews and importing reviews from other sites are not part of f-024.

## Depends on

- f-004 config; f-005 alerts; f-009 personal data and rate limits; f-015 sample rows; f-016 contacts; f-018 email; f-021 business events; f-025 customer portal; f-027 public website.

## Links

- **Uses:** [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (the on-off setting); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (alerts); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (personal data and rate limits); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample rows); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (contacts); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (the request email); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (business events); [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md) (the customer portal); [[[default:shared-features/shared-f-027/scope]]](C:/dev/project-library-global/shared-features/shared-f-027/scope.md) (the public website).
- **Tested by:** [[[default:shared-features/shared-f-024/tests]]](C:/dev/project-library-global/shared-features/shared-f-024/tests.md).
- **Topics:** website pages; marketing; personal data and law.
