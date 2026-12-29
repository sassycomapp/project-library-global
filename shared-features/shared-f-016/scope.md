---
title: "shared-f-016-scope"
updated: "2026-12-28"
doc-id: "mb-906b5e93"
type: feature
tags: ["contacts", "marketing", "personal data and law"]
aliases: ["mb-906b5e93"]
---
# shared-f-016 — Scope

## Purpose

Every person a client deals with has one record, `contacts`, with the whole history of that person in one timeline, created automatically wherever the person first appears, so the team never keeps a spreadsheet. Enquiries are followed through fixed lead stages, and contacts are grouped into segments for marketing and pricing.

## Parts

One part: rules 1 to 14.

## Rules

### Contacts

1. One `contacts` row per person is the only person record of the instance; every table that refers to a person links to it ([[[default:adr-global/adr-single-contacts-table]]](C:/dev/project-library-global/adr-global/adr-single-contacts-table.md)).
2. A booking, order, payment, enquiry, message, lead capture or customer registration finds its contact by email address (trimmed, lowercase), or else by telephone number (E.164), and creates one only when none matches. A match fills only the contact's empty fields; it never overwrites what is there.
3. A contact's status is `lead` until the person's first booking, order, payment or membership, then `customer`; a team member may set `inactive` and set it back. Each night the lifecycle stage of every customer is recalculated from the last booking, order or payment: `active` within 90 days, `at_risk` from 90 to 180 days, `lost` after 180 days; a customer added in the last 30 days with none yet is `new`.
4. Marketing reaches a contact only with recorded consent (`consent`) and no unsubscribe (`email_opt_out`). Consent given on a public form is pending until the person confirms it from a confirmation email (double opt-in); only confirmed consent counts. `do_not_contact` stops every automated message on every channel at once, with no exception; on SMS and WhatsApp only the single confirmation of the opt-out is sent. The outcome of the person's own action is shown on screen and kept in the customer portal: the booking page confirms the booking, and invoices and receipts are in the portal. Each change is recorded on the timeline.
5. The timeline of a contact shows, in time order, every event other features record against the contact and every message to and from the contact on every channel (`messages`, f-048; team inbox email, f-018). Timeline events are never edited; a note is added, never changed.
6. Each feature that links a table to `contacts` registers the link, so that merging and erasure reach every row.
7. Owner, Manager and Admin see and edit every contact. Staff open only the contacts of their own bookings and of leads assigned to them, and add notes to those. Customers see their own contact details in the portal (f-025).
8. Two contacts of one person are merged by an Owner or a Manager: every linked row moves to the kept contact, the timelines join, and the other contact is removed. The merge keeps the strictest privacy choice: `do_not_contact` and `email_opt_out` are true if either contact has them true, and both consent records are kept with their dates and sources.
9. A contact is deleted only by the Owner and only when no booking, order, invoice or payment links to it; any other person leaves through erasure (f-009).
10. Import takes a CSV file with column mapping and matches as in rule 2. The importer states whether marketing consent is held for the list; without it, imported contacts have no marketing consent. Export of contacts as CSV is for the Owner and Manager and is recorded in the audit trail.

### Leads

11. A lead is one enquiry of one contact, created with its contact by an enquiry, a lead capture (f-020) or Add as lead; it moves through the fixed stages `new_enquiry`, `responded`, `meeting_booked`, `proposal_quote`, `won`, `lost_not_fit` and `stalled`. Stages are not customisable; tags are. A lead also carries its sales value, expected close date, company and lost reason, and sales are followed on this one board (f-017, decision 30).
12. Team members move a lead's stage, assign it, set its next action and date, and archive it; every move is recorded on the contact's timeline and counted in the stage movement figure (f-005).

### Segments

13. A segment is a saved set of rules over tags, status, lifecycle stage, source, total spent, number of bookings or orders, the last booking or order date and, in Mybizz-Subs, membership status, combined by "all of" or "any of". Four are built in: New leads (leads added in the last 30 days), Active customers, Inactive customers (`at_risk` or `lost`) and High value (the top tenth by total spent); Mybizz-Subs adds four more: Active, Paused, Overdue and Former members. A segment's members are worked out each time it is used; its count is refreshed nightly.
14. Segments are used by marketing email (f-019) and by any product feature that prices or targets by segment.

## Limits

- Companies, quotes and the sales board are f-017's; lead capture forms are f-020's; tasks and follow-up are f-021's.
- Erasure and access requests are f-009's; f-016 registers its personal data with them.

## Depends on

- f-001: roles; f-005: the figures `new_contacts` and `stage_moves`; f-009: `register_personal_data`; f-015: sample contacts.
- f-048: messages shown on the timeline.

## Links

- **Governs:** [[[default:adr-global/adr-single-contacts-table]]](C:/dev/project-library-global/adr-global/adr-single-contacts-table.md) (one contacts table).
- **Uses:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (roles); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (the new_contacts and stage_moves figures); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (personal data registration and erasure); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample contacts); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (messages shown on the timeline); [[[default:shared-features/shared-f-017/scope]]](C:/dev/project-library-global/shared-features/shared-f-017/scope.md) (companies, quotes and the sales board); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md) (marketing email uses segments); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md) (lead capture forms); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (tasks and follow-up); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-016/tests]]](C:/dev/project-library-global/shared-features/shared-f-016/tests.md).
- **Topics:** contacts; marketing; personal data and law.
