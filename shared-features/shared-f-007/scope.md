---
title: "shared-f-007-scope"
updated: "2026-12-17"
doc-id: "mb-baef81c6"
---
# shared-f-007 — Scope

## Purpose

A team member who is stuck, or has an idea, tells Mybizz from inside the application, without leaving the page, and sees Mybizz's answer there. Help is the client's one way to reach Mybizz's support.

## Parts

f-007 has no parts.

## Rules

1. Every page of the admin area has a Help button. Every team member (Owner, Manager, Admin, Staff) may use it; Customers and visitors use the client's contact form instead.
2. A Help message is a **problem** or **feedback**, with a subject, a message and at most one screenshot (PNG or JPEG, at most 5 MB). The instance adds the client's reference number, the page, the user's name, email address and role, the product and the release; nothing else.
3. No customer data is sent unless the user types or shows it. The form says so before sending.
4. The message goes straight to Mgmt (`mb-5-mgmt` f-078) and the user sees its reference number. If Mgmt cannot be reached, the instance keeps the message in `help_outbox` and sends it as soon as Mgmt answers; the user sees it as waiting.
5. Mgmt holds every ticket, its replies and its status. The instance keeps no copy once Mgmt has the message: the Help view reads them from Mgmt.
6. A user sees their own tickets; the Owner sees every ticket of the instance.
7. A reply from Mybizz appears in the Help view, is emailed to the user, and shows as a notification in the application (`mb-5-mgmt` f-077). The user answers in the same thread.
8. The Help form states Mybizz's response targets: an answer within 24 hours on business days, and, for a problem that stops the client's business, an acknowledgement within 4 business hours.
9. A user sends at most 20 Help messages a day.
10. In the demo apps (f-014) Help messages are marked as coming from a demo, with the prospect's email address.

## Limits

- Handling tickets, the targets' monitoring and the tagging of feedback belong to Mgmt (`mb-5-mgmt` f-078).
- The Help button is not the help video menu (f-006).
- An Owner's request to leave Mybizz is a ticket like any other; the exit itself is `mb-5-mgmt` f-071's.

## Depends on

- f-001: roles and the user's details.
- f-012: the channel from the instance to Mgmt.
- `mb-5-mgmt` f-077 and f-078: notifications and tickets in Mgmt.
