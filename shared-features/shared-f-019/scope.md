---
title: "shared-f-019-scope"
updated: "2026-12-28"
doc-id: "mb-e7d3f8f7"
type: feature
tags: ["marketing", "messages", "reports"]
aliases: ["mb-e7d3f8f7"]
---
# shared-f-019 — Scope

## Purpose

The client keeps in touch with its customers from inside Mybizz, with no separate email marketing service: one-off broadcasts to a segment and automatic sequences that follow each customer, sent from the client's own domain, with ready-made sequences for its trade.

## Rules

1. A campaign is a broadcast (one email to a segment, sent now or at a set time) or a sequence (a series of emails, each a set number of days after the previous one, that each enrolled contact follows on its own). No contact receives the same campaign email twice, save the one case the specification names (1.4 step 2), and a send that stops part-way resumes where it stopped.
2. The Owner and Managers create, edit, test, send, pause and stop campaigns, while marketing is switched on (`marketing_enabled`, f-004).
3. A campaign goes to one segment, or to every contact (f-016). Each email is written in the business language (f-006), with merge fields for the contact's first name and the business name and, in a sequence, any link the product offers for its trigger event (the abandoned cart's restore link), and sent from an address on the client's verified domain (f-018).
4. A contact is enrolled in a sequence by its trigger event, by hand, from a segment, by an automation rule (f-021) or by a lead capture (f-020), and only once at a time. A contact leaves the sequence on its exit event, on unsubscribing, or when it can no longer be emailed.
5. Each product has ready-made sequences, loaded as drafts when the wizard finishes and edited freely: in Mybizz-CS New Client Welcome, Appointment Follow-Up, Re-engagement and Referral Request; in Mybizz-Subs New Member Welcome and Win-Back; in Mybizz-Ecom Welcome, Abandoned Cart and Win-Back.
6. Before sending, a broadcast shows its number of recipients and the month's marketing email against the fair-use limit (`adr-fair-use-limits`); a broadcast that would pass the limit is not sent.
7. A test email goes only to the signed-in user's own address.
8. Every marketing email goes out through f-018's `send_email` as marketing, which stops it for a suppressed address, `do_not_contact`, a sample record, a closed account, a test copy, demo mode, missing marketing consent or a fair-use pause. A person whose processing is restricted (f-009) is not enrolled and is sent nothing.
9. Campaign figures are sent, delivered, clicks, unsubscribes, bounces, complaints, conversions and revenue, per campaign and per day. Clicks are tracked; opens are not (decision 31).
10. A conversion is a payment by a contact within 7 days of the contact's last click in the campaign; its revenue is that payment.
11. A campaign whose unsubscribe rate over 7 days passes 2% raises an alert on the dashboard (f-005).
12. Campaigns, enrolments and clicks are personal data, registered for access and erasure (f-009); sample campaigns show on the team's screens with their results while sample data exists, and count in no usage figure (f-015).

## Limits

- Sending, suppression, unsubscribe and consent checks are f-018's; segments and consent are f-016's; automation rules are f-021's.
- Product features add their own trigger events (rule 4).

## Depends on

- f-004 `marketing_enabled`; f-005 summaries and alerts; f-006 the business language; f-009 restriction and erasure; f-015 sample rows; f-016 contacts, segments and payments; f-018 sending and events; f-020 and f-021 enrolment.

## Links

- **Governs:** [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (the monthly marketing email limit).
- **Uses:** [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (marketing_enabled); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (summaries and the unsubscribe alert); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md) (the business language); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (restriction and erasure); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample rows); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (contacts, segments and payments); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (sending, consent and events); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md) (enrolment from a lead capture); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (enrolment by automation rules).
- **Tested by:** [[[default:shared-features/shared-f-019/tests]]](C:/dev/project-library-global/shared-features/shared-f-019/tests.md).
- **Topics:** marketing; messages; reports.
