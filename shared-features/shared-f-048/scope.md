---
title: "shared-f-048-scope"
updated: "2026-12-28"
doc-id: "mb-693bdfab"
type: feature
tags: ["messages", "contacts", "AI and voice"]
aliases: ["mb-693bdfab"]
---
# shared-f-048 — Scope

## Purpose

The front desk's engine: every enquiry, from email, the website form, the webchat, WhatsApp or SMS, is received once, tied to the right customer, understood, and answered with a drafted reply on the channel it came in on, so no enquiry is missed.

## Parts

- .1 Intake
- .2 Customer and lead
- .3 Understanding and drafting
- .4 Routing and sending

## Rules

1. Every inbound message is stored first, before anything else happens, with its channel and external id; a repeat delivery is ignored. Nothing received is ever changed (Hard Rule 5).
2. WhatsApp, SMS and webchat messages from one sender within 12 seconds of each other are handled as one enquiry.
3. A message that is only STOP, STOPALL, UNSUBSCRIBE, END, QUIT, OPT OUT or their equivalents in the five languages (never CANCEL, which may mean an appointment) sets `do_not_contact` at once; on SMS and WhatsApp the single confirmation of the opt-out is sent, and nothing else is ever sent automatically to that contact on any channel (f-016 rule 4).
4. The customer is matched to a contact by email address or by phone number in E.164 form, or a new contact is created (f-016). A new enquiry with no open lead creates a lead; any inbound message resets the lead's follow-up (f-021).
5. The AI classifies each enquiry (new lead, existing customer, supplier, spam, unsupported), extracts its details, judges its urgency, says whether it needs custom pricing or a commitment, and drafts a reply from the client's knowledge only (f-043). The application validates every field and checks every claim; the AI proposes and the application decides (Hard Rule 7).
6. The reply is drafted in the customer's language when that is English, French, German, Spanish or Italian, and in English otherwise.
7. No AI processing happens for a restricted person (f-009), outside the AI's monthly ceiling or in the AI fallback (f-022): the enquiry waits for a team member to reply by hand.
8. Spam is kept apart in a Spam list, from which a team member releases a message to the front desk.
9. Urgent and high-value enquiries notify the assigned team member and the Owner at once.
10. The reply goes back on the channel the enquiry came in on, under the approval mode (f-049), at most 40 messages an hour per channel; no list or batch sending exists. A reply sent without a person's approval ends with one line saying it was written by the business's AI assistant.
11. Every message shows on the contact's timeline; a person's messages are erased with the person (f-009).
12. Sample rows are never used in a customer's reply outside demo mode (f-015).

## Limits

- Replies only: campaigns are f-019's, follow-ups are f-021's and are drafted here. No attachments are sent by the front desk.

## Depends on

- f-009 restriction and erasure; f-011 test copy; f-013 closed public pages; f-015 sample data; f-016 contacts and leads; f-018 email; f-020 enquiry form; f-021 follow-ups and events; f-022 AI layer; f-043 knowledge; f-044 webchat; f-046 WhatsApp; f-047 SMS; f-049 approval and the action queue.

## Links

- **Governs:** [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (decisions 17 and 47).
- **Uses:** [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (restriction and erasure); [[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md) (test copy); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md) (closed public pages); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample data); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (contacts and leads); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (email); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md) (enquiry form); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (follow-ups and events); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (AI layer); [[[default:shared-features/shared-f-043/scope]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md) (knowledge); [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md) (webchat); [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md) (WhatsApp); [[[default:shared-features/shared-f-047/scope]]](C:/dev/project-library-global/shared-features/shared-f-047/scope.md) (SMS); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md) (approval and the action queue); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-048/tests]]](C:/dev/project-library-global/shared-features/shared-f-048/tests.md).
- **Topics:** messages; contacts; AI and voice.
