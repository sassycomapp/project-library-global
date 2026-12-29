---
title: "shared-f-044-scope"
updated: "2026-12-28"
doc-id: "mb-1e1253d5"
type: feature
tags: ["messages", "AI and voice", "website pages"]
aliases: ["mb-1e1253d5"]
---
# shared-f-044 — Scope

## Purpose

A chat bubble on the client's own website, answered by the front desk AI from the client's approved knowledge, where a visitor can ask a question at any hour and the conversation continues by email or SMS once the visitor leaves.

## Parts

- .1 Chat bubble and window
- .2 Conversation
- .3 Contact details and follow-up

## Rules

1. The bubble is added by the one line of code of f-020 (`/_/api/embed.js`) when the webchat is switched on and the client has published a Privacy Policy (f-026). The chat window is a page of the instance shown in a frame, and only the website domains the client lists (`allowed_origins`, f-004) may show it.
2. Every chat opens with a line telling the visitor that the visitor is talking to the business's AI assistant, and with "See our Privacy Policy" while the client's Privacy Policy is published (f-026).
3. The chat window's own texts are in the visitor's browser language when it is one of the five languages, otherwise in the business language; the AI answers in the visitor's language (f-048).
4. A conversation is kept by a random session key held in the visitor's browser from the first message sent; the instance stores only a hash of the key. A visitor who returns within 30 days sees the conversation and its replies.
5. Every message the visitor sends is an inbound message of f-048, answered from the knowledge pack of f-043, under the approval mode of f-049. A reply the approval mode allows is shown at once; otherwise the chat shows "A team member will reply shortly", and the approved reply is shown in the chat and also sent by email or SMS to the details the visitor left. A visitor who sends an opt-out word (f-048 rule 3) sees the opt-out confirmation in the chat; no confirmation email is sent.
6. The chat asks for a name and an email address or phone number once the first answer is given, and again before a reply waits for approval. The details create or match the contact and the lead (f-016, source `webchat`). They are used to answer the enquiry only; leaving them never gives marketing consent.
7. A team member can reply in the chat from the inbox. Once a team member has replied, nothing in that conversation is sent without a team member's approval.
8. Spam and abuse: limits per hashed network address and per conversation, and the same quiet answer for refused messages as for accepted ones.
9. A conversation in which the visitor never left contact details is deleted with its messages after the number of days the client sets (default 90, from 30 to 365).
10. Sample rows never reach a visitor's answer outside demo mode (f-015, f-043).
11. The chat window meets WCAG 2.2 AA: full keyboard use, new messages announced to screen readers, and the palette of f-010.

## Limits

- Text chat only; speech in the chat is f-045's. No file uploads in the chat. A message is at most 2,000 characters.

## Depends on

- f-004 settings; f-009 rate limits; f-010 palette; f-015 sample data; f-016 contacts and leads; f-020 embed script; f-026 Privacy Policy; f-043 knowledge; f-048 enquiry handling; f-049 approval.

## Links

- **Governs:** [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (decision 17).
- **Uses:** [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (settings); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (rate limits); [[[default:shared-features/shared-f-010/scope]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md) (palette); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (sample data); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (contacts and leads); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md) (embed script); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (Privacy Policy); [[[default:shared-features/shared-f-043/scope]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md) (knowledge); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (enquiry handling); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md) (approval); [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-044/tests]]](C:/dev/project-library-global/shared-features/shared-f-044/tests.md).
- **Topics:** messages; AI and voice; website pages.
