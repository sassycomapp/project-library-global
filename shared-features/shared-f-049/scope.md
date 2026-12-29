---
title: "shared-f-049-scope"
updated: "2026-12-28"
doc-id: "mb-6754048c"
type: feature
tags: ["messages", "screens"]
aliases: ["mb-6754048c"]
---
# shared-f-049 — Scope

## Purpose

Decides which replies need a person and which the front desk may send itself, and gathers everything that needs the team into one action queue: "the things that need you today". In Mybizz-FDA the action queue is the home screen.

## Parts

- .1 Approval modes
- .2 The action queue

## Rules

1. The Owner or a Manager sets the approval mode: draft only (a team member writes or edits and sends), approve before send (the default; one-click approval), or autonomous for low-risk replies.
2. In onboarding the Owner sets the mode and pledges that the front desk is used for one-to-one replies only, never for bulk or unsolicited messages; the pledge is recorded once with the Owner and the time.
3. Autonomous sending applies only to fixed texts the client has approved, never to text the AI writes: the client's acknowledgement saved reply (f-043), sent at once to a new enquiry while the AI's own draft waits for approval, and the booking confirmations and reminders of f-031. It applies only when the enquiry is of normal urgency, nothing is marked for review, no custom pricing or commitment is involved, and the conversation has no reply from a team member. Everything else waits for a person.
4. Nothing marked for review (f-043) is ever sent without a person's approval, in any mode.
5. Approving, editing, rejecting with a reason, dismissing and snoozing are one action each. An edit is saved as a new message and the draft is kept as it was (Hard Rule 5); every action records the user and the time (Hard Rule 6).
6. The action queue holds every reply waiting for a person and every failure or warning the features raise: a disconnected channel, a failed send, an AI error, the AI ceiling, a refused webhook, a paused template, a fall in WhatsApp quality, a silent SMS phone, a failed backup and a changed booking. Nothing fails silently (Hard Rule 10).
7. A reply waiting more than 24 hours rises to high priority and notifies the Owners.
8. Owners and Managers see and act on every item. Admin and Staff act on replies assigned to them or to no one; channel, AI and system items are for Owners and Managers.
9. Sample rows raise no item outside demo mode (f-015).

## Limits

- One queue per instance. No sending of anything the front desk did not draft or a team member did not write.

## Depends on

- f-001 roles and audit; f-003 onboarding; f-004 settings; f-005 dashboard figures; f-008 backups; f-015 sample data; f-018 email to team members; f-021 follow-ups; f-022 AI fallback; f-031 bookings; f-043 knowledge; f-044 to f-048 channels and enquiry handling.

## Links

- **Governs:** [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (decision 17).
- **Uses:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (roles and audit); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (onboarding); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (settings); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (dashboard figures); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (backups); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample data); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (email to team members); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (follow-ups); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (AI fallback); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (bookings); [[[default:shared-features/shared-f-043/scope]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md) (knowledge); [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md) (channels and enquiry handling); [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md) (channels and enquiry handling); [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md) (channels and enquiry handling); [[[default:shared-features/shared-f-047/scope]]](C:/dev/project-library-global/shared-features/shared-f-047/scope.md) (channels and enquiry handling); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (channels and enquiry handling).
- **Tested by:** [[[default:shared-features/shared-f-049/tests]]](C:/dev/project-library-global/shared-features/shared-f-049/tests.md).
- **Topics:** messages; screens.
