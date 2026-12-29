---
title: "shared-f-025-scope"
updated: "2026-12-28"
doc-id: "mb-71bf196f"
type: feature
tags: ["screens", "access and roles", "contacts"]
aliases: ["mb-71bf196f"]
---
# shared-f-025 — Scope

## Purpose

Gives each customer of the client a signed-in place to see and manage the customer's own bookings, orders, membership, quotes, invoices, reviews and details, so the business answers fewer routine questions.

## Rules

1. The customer portal is the Customer role's whole application (f-001): a Customer signs in with a password and a second factor and sees only the Customer's own records, those linked to the Customer's contact (`users.contact_id`).
2. A person receives a Customer account only from the server (f-001 rule 6): after a first booking, order, payment, accepted quote or membership, the confirmation email offers portal access; a team member can invite a contact from the contact record; and a person whose email belongs to such a contact can ask for access on the sign-in page. Asking for access never reveals whether an address is known.
3. The portal is made of sections. Each feature adds its own section and its own My Dashboard summary; a section shows only where the product has the feature.
4. Every product's portal has My Dashboard, My Invoices (f-032), My Quotes (f-017), My Reviews (f-024) and Account. Each product's own sections are named in its design documents, for example My Bookings and My Packages (Mybizz-CS), My Membership, Membership Card and My Content (Mybizz-Subs), and My Orders with tracking, downloads and returns (Mybizz-Ecom).
5. In Account the Customer changes name, phone and address, changes the sign-in email through f-001's confirmed change, language, password and second factor, chooses whether to receive marketing email, and asks for a copy or the erasure of the Customer's personal data (f-009).
6. The Customer contacts the business through the enquiry form, opened from the portal with the Customer's name and email filled in; there is no ticket system for customers.
7. Every portal server function checks on the server that the signed-in user is a Customer and that each record belongs to the Customer's contact; any other record is refused as not found.
8. While the public website is closed for non-payment (f-013), the portal shows "temporarily unavailable"; until then it keeps working.
9. Sample records never show in the portal outside demo mode (f-015); in demo mode the Customer role opens the portal on the sample business (f-014).
10. The portal uses the client's palette and logo (f-010) and the Customer's own language (f-006), with the same tooltips and help as every page.

## Limits

- Paying an invoice and changing a membership card go through Stripe-hosted pages (f-032, `mb-2-subs` f-051).
- What each section shows and does is set by the feature that owns it.

## Depends on

- f-001 accounts and roles; f-006 language; f-009 data requests; f-010 design; f-013 suspension; f-014 demo mode; f-015 sample rows; f-016 contacts and email preferences; f-017 quotes; f-018 email; f-020 enquiry form; f-024 reviews; f-032 invoices.

## Links

- **Uses:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (accounts and roles); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md) (the Customer's language); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (data requests); [[[default:shared-features/shared-f-010/scope]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md) (palette and logo); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md) (suspension); [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md) (demo mode); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample rows); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (contacts and email preferences); [[[default:shared-features/shared-f-017/scope]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md) (quotes); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (email); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md) (the enquiry form); [[[default:shared-features/shared-f-024/scope]]](C:/dev/project-library-global/shared-features/shared-f-024/scope.md) (reviews); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (invoices).
- **Tested by:** [[[default:shared-features/shared-f-025/tests]]](C:/dev/project-library-global/shared-features/shared-f-025/tests.md).
- **Topics:** screens; access and roles; contacts.
