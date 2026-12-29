---
title: "shared-f-021-scope"
updated: "2026-12-28"
doc-id: "mb-85a02956"
type: feature
tags: ["messages", "contacts", "business"]
aliases: ["mb-85a02956"]
---
# shared-f-021 — Scope

## Purpose

Nothing is forgotten: a customer who goes quiet is followed up politely, every job for the team is a task with a due date and an owner, and repeated work runs by itself when something happens in the business.

## Parts

| Part | Name | Rules |
|---|---|---|
| f-021.1 | Automatic follow-up of a quiet conversation | 1 to 5 |
| f-021.2 | Tasks | 6 to 9 |
| f-021.3 | Automation rules and the business events | 10 to 15 |

Rules 16 and 17 apply to every part.

## Rules

### f-021.1 Follow-up

1. When a customer has not replied to the business's last message on an open lead for the set delay (`followup_delay_hours`, f-004), a short, friendly follow-up is drafted on the same conversation and channel, under the approval mode (f-049).
2. Follow-ups stop at once on any message from the customer, on `do_not_contact` (f-016), on a restriction (f-009), or after the set number of attempts (`followup_max_attempts`, f-004); after the last attempt with no reply the lead becomes `stalled` (f-016).
3. A follow-up answers the customer's own enquiry, so it needs no marketing consent; it is never sent while the client's public pages are closed (f-013), in a test copy to anyone but a team member (f-011), or for a sample record outside demo mode (f-015).
4. On WhatsApp outside the 24-hour window, the follow-up uses an approved template, only for a contact who has answered YES (f-046 rule 6).
5. After a meeting with a lead takes place (f-031), a follow-up draft is prepared for the assigned team member.

### f-021.2 Tasks

6. A task has a title, an optional contact and lead, an assigned team member, a due date and time, and notes; it is open until it is completed, and the completion is timed.
7. Tasks are created by hand, by an automation rule (rule 10), by a feature for its own work (for example a failed membership payment, f-051), or by voice (f-023); each task records its source.
8. The Owner, Managers and Admins see every task; Staff see the tasks assigned to them and create tasks for themselves.
9. When a task falls due, its assignee receives one email reminder, and the task shows as due on the dashboard (f-005).

### f-021.3 Automation rules and business events

10. A business event is something that happens in the business, fired once by the feature where it happens: `contact_created`, `lead_captured`, `enquiry_received`, `payment_received`, `customer_lapsed`, `invoice_overdue`, `booking_completed`, and each product's own. Sequences (f-019) and automation rules both start from these events; no other list of events exists.
11. The Owner and Managers create automation rules: one event, optional conditions (a service, a segment, a tag), an optional wait of whole days, and one or more actions: create a task, send an email, enrol in a sequence (f-019), add a tag.
12. A rule runs once per event; a rule's actions fire no further events, so no rule can start a loop.
13. An email sent by a rule is marketing email: it needs marketing consent and carries the unsubscribe link (f-018, f-019).
14. Before any email or enrolment, a rule checks the person's restriction (f-009); every send passes f-018's checks, so `do_not_contact`, a closed account, a test copy, demo mode and sample rows stop it.
15. Every run is recorded with its result, and the Owner sees each rule's runs.

### Every part

16. Tasks and runs that name a person are personal data, registered for access and erasure (f-009).
17. Screens are in the user's language and messages in the business language or the customer's (f-006); the fixed texts exist in all five languages.
18. A completed task is deleted 90 days after it was completed (regulatory compliance baseline); an open task is kept.

## Limits

- Drafting and sending replies is f-048's and f-049's; sequences are f-019's; reviews requested after a visit are f-024's.

## Depends on

- f-004 follow-up settings; f-005 the dashboard; f-006 languages; f-009 restriction and erasure; f-011 test copy; f-013 closed public pages; f-015 sample rows; f-016 contacts, leads, segments and tags; f-018 email; f-019 sequences; f-023 voice; f-031 meetings; f-046 WhatsApp templates; f-048 the conversation; f-049 approval modes.

## Links

- **Governs:** [[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md) (completed task retention).
- **Uses:** [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (follow-up settings); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (the dashboard); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md) (languages); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (restriction and erasure); [[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md) (test copy); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md) (closed public pages); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample rows); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (contacts, leads, segments and tags); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (email); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md) (sequences); [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md) (tasks by voice); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (meetings); [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md) (WhatsApp templates); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (the conversation); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md) (approval modes); [[[default:shared-features/shared-f-024/scope]]](C:/dev/project-library-global/shared-features/shared-f-024/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-021/tests]]](C:/dev/project-library-global/shared-features/shared-f-021/tests.md).
- **Topics:** messages; contacts; business.
