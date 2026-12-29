---
title: "shared-f-049-tests"
updated: "2026-12-28"
doc-id: "mb-8c0902b8"
type: test
tags: ["messages", "testing"]
aliases: ["mb-8c0902b8"]
---
# shared-f-049 — Acceptance tests

Shared by every product that uses f-049. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-049-AT-01 | A new instance | Open the approval settings | Mode `approve_before_send` | 1 | LG |
| f-049-AT-02 | `draft_only` | A draft arrives | An item; no one-click Approve; nothing sent | 1 | BR |
| f-049-AT-03 | Onboarding | The Owner gives the pledge; then again | Recorded once with Owner and time; the second refused | 2 | SC |
| f-049-AT-04 | `autonomous_low_risk`; an acknowledgement draft with no review mark | Draft arrives | The approved acknowledgement saved reply sent at once, with the AI line (f-048); the AI draft waits as an item | 3 | LG |
| f-049-AT-05 | `autonomous_low_risk`; the AI labels a full answer giving advice as `acknowledgement` | Draft arrives | Only the saved acknowledgement text is sent; the AI's answer waits for approval | 3 | SC |
| f-049-AT-06 | `autonomous_low_risk`; no approved acknowledgement reply for SMS | An SMS enquiry arrives | Nothing sent automatically; an item | 3 | BR |
| f-049-AT-07 | `autonomous_low_risk`; a draft quoting a price | Draft arrives | An item; not sent | 3 | BR |
| f-049-AT-08 | `autonomous_low_risk`; a `needs_review` booking confirmation | Draft arrives | An item; not sent | 4 | SC |
| f-049-AT-09 | `autonomous_low_risk`; webchat with a team reply | The visitor asks again | An item; not sent | 3 | BR |
| f-049-AT-10 | An `approve_reply` item | A Staff member edits and sends | A new message sent; the draft `superseded` and unchanged; both name the user | 5 | DM |
| f-049-AT-11 | An item | Reject without a reason | `reason_required` | 5 | BR |
| f-049-AT-12 | An item | Snooze until tomorrow 09:00 | Hidden until then; back at 09:00 | 5 | LG |
| f-049-AT-13 | An SMS phone silent twice in one hour | Both checks run | One `device_stale` item; closed when the phone returns | 6 | BR |
| f-049-AT-14 | A backup step fails | The run ends | A `backup_failed` item | 6 | BR |
| f-049-AT-15 | An `approve_reply` item 25 hours old | Run `escalate_items` | High priority; each Owner emailed once | 7 | LG |
| f-049-AT-16 | A Staff member | Open the queue | Only replies assigned to them or to no one; no channel or AI items | 8 | SC |
| f-049-AT-17 | A Staff member | Call `approve` on a reply assigned to another | `not_allowed` | 8 | SC |
| f-049-AT-18 | Sample contact outside demo mode | An item would be raised | None raised | 9 | DM |
| f-049-AT-19 | Ten approvals: 6 unedited, 2 with one word changed, 2 rewritten | Read the dashboard | `approvals_total` 10; `approvals_unedited` 8 | 5 | LG |
| f-049-AT-20 | The AI fallback in force | An enquiry arrives | An item with no draft; the team member writes and sends | 1 | BR |

## Links

- **Built from:** [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md); [[[default:shared-features/shared-f-049/specification]]](C:/dev/project-library-global/shared-features/shared-f-049/specification.md).
- **Topics:** messages; testing.
