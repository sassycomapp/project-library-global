---
title: "shared-f-046-scope"
updated: "2026-12-28"
doc-id: "mb-7e438c97"
type: feature
tags: ["messages", "outside services"]
aliases: ["mb-7e438c97"]
---
# shared-f-046 — Scope

## Purpose

Lets the client's customers write to the business on WhatsApp and receive replies there, through Meta's official WhatsApp Business Platform, on the client's own WhatsApp Business account and number.

## Parts

- .1 Connecting the number
- .2 Receiving messages
- .3 Sending replies and templates

## Rules

1. The WhatsApp channel shows only while `whatsapp_available` is on; Mgmt switches it on for every instance once Mybizz is a verified Meta Tech Provider (`mb-5-mgmt` f-077).
2. The Owner connects the client's own number through Meta's Embedded Signup in the setup wizard or Settings → Channels. The client holds its own WhatsApp Business account and pays Meta directly for messages. Where Meta allows it, a number already used in the WhatsApp Business app stays usable in the app at the same time.
3. Mybizz's Meta app secret never enters an instance. Mgmt exchanges the sign-up code for the client's business token, which is held in the instance's Vault, and Mgmt receives Meta's webhooks, checks their signature and passes each one at once to the instance that owns the number, keeping nothing.
4. Every inbound message is handled by f-048 like any other channel. Voice notes are turned into text; images (JPEG, PNG, WebP) and PDF documents up to 5 MB whose content matches their declared type are kept in the client's own storage for as long as their message, opened by the team only through short-lived links, and deleted when the customer's data is erased (f-009); other kinds are noted and the customer is asked to write.
5. A free-form reply is sent only within 24 hours of the customer's last message. Outside that window only Mybizz's approved utility templates are sent: a reply waiting to be read, an enquiry follow-up (f-021), a booking confirmation and a booking reminder (f-031).
6. A follow-up, booking confirmation or booking reminder template goes only to a contact who first wrote to the business on WhatsApp, was asked in the first reply to answer YES to receive them, answered YES and has not opted out. The reply-waiting template, which answers the customer's own question, goes only to a contact who wrote to the business on WhatsApp and has not opted out. STOP and its equivalents end all WhatsApp messages to that contact at once (f-048).
7. The front desk answers questions about the client's own business only, from the client's knowledge (f-043), as Meta's terms for business AI require; it is never offered as a general-purpose assistant.
8. A disconnected number, a template rejected or paused by Meta, or a fall in the number's quality rating raises a high-priority action-queue item (f-049).
9. The Owner can disconnect the number; the token is deleted, Mgmt stops passing its webhooks, and no message is sent afterwards.

## Limits

- One WhatsApp number per instance. No broadcasts, marketing templates or group chats. No voice or video calls.

## Depends on

- f-002 the Vault; f-003 setup wizard; f-004 settings; f-008 storage; f-012 management endpoint and instance requests; f-016 contacts; f-021 follow-ups; f-031 bookings; f-043 knowledge; f-045 transcription path; f-048 enquiry handling; f-049 approval and the action queue; `mb-5-mgmt` f-070, f-074, f-077, f-079.

## Links

- **Governs:** [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (decision 17).
- **Uses:** [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) (the Vault); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (setup wizard); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (settings); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (storage); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (management endpoint and instance requests); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (contacts); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (follow-ups); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (bookings); [[[default:shared-features/shared-f-043/scope]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md) (knowledge); [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md) (transcription path); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (enquiry handling); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md) (approval and the action queue); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-046/tests]]](C:/dev/project-library-global/shared-features/shared-f-046/tests.md).
- **Topics:** messages; outside services.
