---
title: "shared-f-047-scope"
updated: "2026-12-28"
doc-id: "mb-02fede03"
type: feature
tags: ["messages", "outside services"]
aliases: ["mb-02fede03"]
---
# shared-f-047 — Scope

## Purpose

Lets the client's customers text the business's own mobile number and receive replies by text, sent from the client's own Android phone, so the client pays only its phone plan.

## Parts

- .1 Connecting the phone
- .2 Receiving and sending texts
- .3 Phone health

## Rules

1. SMS travels through the client's own Android phone and number, running the SMSGate app in its cloud server mode. The Owner enters the SMSGate username, password, signing key and encryption passphrase in the setup wizard or Settings → Channels; each is held in the Vault (f-002).
2. SMSGate's end-to-end encryption is always on, so SMSGate's cloud server passes only encrypted text; every webhook is checked against its signature and timestamp, and a webhook older than 5 minutes is refused.
3. Every inbound text is handled by f-048 like any other channel; the contact is matched by the phone number in E.164 form.
4. Replies go to one number at a time, at most 640 characters (4 text segments), under the approval mode (f-049) and f-048's outbound limit. No bulk, broadcast or marketing texts are sent.
5. STOP and its equivalents end all texts to that number at once (f-048).
6. The phone is checked every 15 minutes; a phone not seen for 30 minutes, a failed send, or a refused webhook signature raises a high-priority action-queue item (f-049).
7. Before connecting, the Owner is told that texts are sent under the client's own phone plan and carrier terms, and that some carriers, notably in the United States and Canada, restrict business texting from a personal plan; and that the SMSGate app is not on Google Play, so it is downloaded from its maker and Android warns during the install. The client decides whether to use the channel.
8. The Owner can disconnect the phone; the webhooks are removed, the Vault entries deleted, and no text is sent afterwards.

## Limits

- One phone per instance. Text only: no picture messages. Delivery depends on the phone being on, charged and connected.

## Depends on

- f-002 the Vault; f-003 setup wizard; f-004 settings; f-009 rate limits; f-016 contacts; f-021 follow-ups; f-048 enquiry handling; f-049 approval and the action queue; f-071 client exit.

## Links

- **Governs:** [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (decision 17).
- **Uses:** [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) (the Vault); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (setup wizard); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (settings); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (rate limits); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (contacts); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (follow-ups); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (enquiry handling); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md) (approval and the action queue).
- **Tested by:** [[[default:shared-features/shared-f-047/tests]]](C:/dev/project-library-global/shared-features/shared-f-047/tests.md).
- **Topics:** messages; outside services.
