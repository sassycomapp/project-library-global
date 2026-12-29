---
title: "shared-f-045-scope"
updated: "2026-12-28"
doc-id: "mb-a3f0ae55"
type: feature
tags: ["AI and voice", "messages"]
aliases: ["mb-a3f0ae55"]
---
# shared-f-045 — Scope

## Purpose

Lets a visitor speak to the webchat instead of typing, and hear the reply read aloud in a natural voice, so a question can be asked hands-free on a phone.

## Parts

- .1 Speaking to the chat
- .2 Spoken replies

## Rules

1. The Owner or a Manager switches voice on for the webchat (Settings → Voice). Only then does the chat show a microphone button and ask the browser for the microphone.
2. Before the first recording the chat tells the visitor that the speech is turned into text by an AI service and that no recording is kept; the visitor's tap on the microphone starts the recording, and the browser asks its own permission.
3. The recording is turned into text by Groq Whisper through Mgmt's AI and voice gateway (`mb-5-mgmt` f-079) and then handled exactly as a typed message (f-044, f-048). No audio is stored by the instance, the gateway or the provider.
4. A reply to a spoken message is shown and read aloud. The reply is spoken in the language it is written in (f-048): in the client's chosen voice (`natural_voice_name`) when that is the business language, otherwise in that language's default Amazon Polly neural voice (f-023). When Polly does not answer, or the client's AI and voice cap is reached, the browser's own voice reads it in the same language.
5. The visitor can switch spoken replies off and on in the chat; replies to typed messages are not spoken unless the visitor switches them on. When the browser blocks sound, the reply shows a Play button; a reply is never silently left unspoken.
6. Each recording is at most 60 seconds. Voice is limited per hashed network address and per conversation, and in demo mode as f-014 sets; at a limit the chat asks the visitor to type.
7. When the microphone is refused, missing or not allowed by the website, the button is hidden and the chat works by typing.
8. No voice is ever cloned or imitated (Hard Rule 12).

## Limits

- Speech in the five languages only; a recording in another language is turned into text as Whisper hears it and answered as f-048 answers that language. No voice calls or phone lines.

## Depends on

- f-004 settings; f-009 rate limits; f-014 demo mode; f-022 AI layer and usage; f-023 voices; f-044 webchat; f-048 enquiry handling; `mb-5-mgmt` f-079 gateway.

## Links

- **Governs:** [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (decisions 21 and 50).
- **Uses:** [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (settings); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (rate limits); [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md) (demo mode); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (AI layer and usage); [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md) (voices); [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md) (webchat); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (enquiry handling).
- **Tested by:** [[[default:shared-features/shared-f-045/tests]]](C:/dev/project-library-global/shared-features/shared-f-045/tests.md).
- **Topics:** AI and voice; messages.
