---
title: "shared-f-007-scope"
updated: "2026-12-28"
doc-id: "mb-baef81c6"
type: feature
tags: ["messages", "screens", "outside services"]
aliases: ["mb-baef81c6"]
---
# shared-f-007 — Scope

## Purpose

A team member who is stuck, or has an idea, tells Mybizz from inside the application, without leaving the page, and sees Mybizz's answer there. Help is the client's one way to reach Mybizz's support.

## Parts

f-007 has no parts.

## Rules

1. Every page of the admin area has a Help button. Every team member (Owner, Manager, Admin, Staff) may use it; Customers and visitors use the client's contact form instead.
2. A Help message is a **problem** or **feedback**, with a subject, a message and at most one screenshot (PNG or JPEG, at most 5 MB). A problem has a box, "This stops my business". The instance adds the client's reference number, the page, the user's name, email address, role and language, the product and the release; nothing else.
3. No customer data is sent unless the user types or shows it. The form says so before sending.
4. A message, new or a reply, goes straight to Mgmt (`mb-5-mgmt` f-078), and a new one shows its reference number. If Mgmt cannot be reached, the instance keeps the message in `help_outbox` and sends it as soon as Mgmt answers; the user sees it as waiting.
5. Mgmt holds every ticket, its replies and its status. The instance keeps no copy once Mgmt has the message: the Help view reads them from Mgmt.
6. A user sees their own tickets; the Owner sees every ticket of the instance, except in a demo app (rule 10).
7. A reply from Mybizz appears in the Help view, is emailed to the user, and shows as a notification in the application (`mb-5-mgmt` f-077). The user answers in the same thread.
8. The Help form states Mybizz's response targets: an answer within 24 hours, and, for a problem that stops the client's business, an acknowledgement within 4 business hours. Business hours are 09:00 to 17:00 UK time, every day.
9. A user sends at most 20 Help messages a day.
10. In the demo apps (f-014) Help messages are marked as coming from a demo, with the prospect's email address, and each prospect sees only their own.

## Limits

- Handling tickets, the targets' monitoring and the tagging of feedback belong to Mgmt (`mb-5-mgmt` f-078).
- The Help button is not the help video menu (f-006).
- An Owner's request to leave Mybizz is a ticket like any other; the exit itself is `mb-5-mgmt` f-071's.

## Depends on

- f-001: roles and the user's details.
- f-012: the channel from the instance to Mgmt.
- `mb-5-mgmt` f-077 and f-078: notifications and tickets in Mgmt.

## Links

- **Governs:** [[[default:adr-global/adr-client-data-management-rights-and-mybizz-retention-boundary]]](C:/dev/project-library-global/adr-global/adr-client-data-management-rights-and-mybizz-retention-boundary.md) (what Mybizz may hold of client data).
- **Uses:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (roles and the user's details); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (the channel from the instance to Mgmt); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md) (the separate help video menu); [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md) (demo marking of Help messages).
- **Tested by:** [[[default:shared-features/shared-f-007/tests]]](C:/dev/project-library-global/shared-features/shared-f-007/tests.md).
- **Topics:** messages; screens; outside services.
