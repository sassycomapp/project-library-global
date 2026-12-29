---
title: "shared-f-045-tests"
updated: "2026-12-28"
doc-id: "mb-8b0e56a3"
type: test
tags: ["AI and voice", "testing"]
aliases: ["mb-8b0e56a3"]
---
# shared-f-045 — Acceptance tests

Shared by every product that uses f-045. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-045-AT-01 | Voice off | Open the chat | No microphone button; the iframe has no microphone permission | 1 | LG |
| f-045-AT-02 | Voice on | Tap the microphone the first time | The notice shows; the browser asks only after Continue | 2 | SC |
| f-045-AT-03 | Voice on | Ask a question by voice | The text shows as the visitor's message and is answered as a typed one; no audio stored | 3 | LG |
| f-045-AT-04 | Business in French; voice Léa chosen | A visitor speaks French | The reply is shown and spoken by Léa | 4 | IN |
| f-045-AT-05 | Business in French | A visitor speaks German | The reply is written and spoken in German by Vicki | 4 | IN |
| f-045-AT-06 | Polly does not answer within 5 seconds | Ask by voice | The browser's voice reads the reply in the same language | 4 | IN |
| f-045-AT-07 | The AI and voice cap reached | Ask by voice | The visitor is asked to type; replies read by the browser's voice | 4 | BR |
| f-045-AT-08 | A typed question; spoken replies off | Ask | The reply is not spoken | 5 | LG |
| f-045-AT-09 | The visitor switches spoken replies on | Type a question | The reply is spoken | 5 | LG |
| f-045-AT-10 | Safari on iPhone; a spoken question | The reply arrives through the poll 10 seconds after the tap | The reply is spoken | 5 | LG |
| f-045-AT-11 | The browser refuses playback | A spoken reply arrives | A Play button shows on the reply; a tap plays it | 5 | LG |
| f-045-AT-12 | Recording running | Speak for 70 seconds | Recording stops at 60 seconds and is sent | 6 | BR |
| f-045-AT-13 | One network address | Send 21 recordings in an hour | The 21st returns `type_instead`; no Groq call | 6 | SC |
| f-045-AT-14 | Demo mode | Send 11 recordings in a day in one session | The 11th asks the visitor to type | 6 | DM |
| f-045-AT-15 | The visitor refuses the microphone | Tap the microphone | The button hides; typing works | 7 | LG |
| f-045-AT-16 | A message of another session | Call `speak` with its id | Refused; nothing spoken | 6 | SC |
| f-045-AT-17 | Voice settings | List the voices | Only Amazon Polly neural voices of the business language; no custom or cloned voice | 8 | BR |

## Links

- **Built from:** [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md); [[[default:shared-features/shared-f-045/specification]]](C:/dev/project-library-global/shared-features/shared-f-045/specification.md).
- **Topics:** AI and voice; testing.
