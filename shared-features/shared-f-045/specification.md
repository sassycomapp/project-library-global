---
title: "shared-f-045-specification"
updated: "2026-12-28"
doc-id: "mb-1243d8c8"
type: feature
tags: ["AI and voice", "messages", "security"]
aliases: ["mb-1243d8c8"]
---
# shared-f-045 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 Settings

1. Settings → Voice (f-004 tab `voice`, Owner and Manager) holds `webchat_voice_enabled` (default off) and `natural_voice_name` (f-004, f-023 1.8), with a Play sample button for each voice of the business language.
2. `/_/api/embed.js` (f-020) sets `allow="microphone"` on the chat iframe only while `webchat_voice_enabled` is on; the instance's `Permissions-Policy` keeps `microphone=(self)` (`spec-client-instance-hosting` section 3).

### 1.2 Speaking to the chat (f-045.1)

1. The chat page shows the microphone button when voice is on, `navigator.mediaDevices.getUserMedia` exists and the frame is allowed the microphone. The first tap shows the notice of rule 2 with Continue; Continue asks the browser's permission. A refusal hides the button for the session.
2. The page records with `MediaRecorder` (Opus in WebM, or the browser's own format) while the visitor holds or taps; it stops at 60 seconds.
3. `POST /_/api/webchat/voice` (session key, audio) runs the checks of f-044 specification 1.2 step 2, then:
   - `check_rate("chat-voice:" + the hashed network address, 20, 1 hour)` and `check_rate("chat-voice-session:" + session id, 20, 1 hour)` (f-009);
   - in demo mode, `check_rate("voice_demo:chat:" + session id, 10, 1 day)` (f-014);
   - audio at most 2 MB.
   A failed check returns `type_instead`, and the chat asks the visitor to type.
4. The instance sends the audio through the gateway to Groq Whisper with no language set, so Whisper detects it, and keeps nothing of it. `ai_usage` records purpose `webchat_transcribe` (f-022). The text returns to the page, is shown as the visitor's message, and is stored and handled as f-044 specification 1.2 step 3, with `messages.metadata.voice` true; `webchat_sessions.voice_used` is set.
5. On `capped` or a gateway error the chat says that speaking is not available just now and asks the visitor to type.

### 1.3 Spoken replies (f-045.2)

1. Each outbound message shown in a session is spoken when the visitor's message it answers was spoken, or when the visitor has switched spoken replies on; the speaker button in the chat header switches them off and on, held in the page's state.
2. `POST /_/api/webchat/speak` (session key, message id) checks that the message belongs to the session and has not been spoken more than twice, then passes its text through the gateway to Amazon Polly with the voice of rule 4 and returns the audio; `ai_usage` records purpose `webchat_speech`. Nothing is stored.
3. The voice: the reply's `messages.language` (f-048); `natural_voice_name` when that is the business language; otherwise that language's default voice (f-023 specification 1.8). A reply in a language outside the five is not spoken by Polly; the browser's voice reads it when it has one.
4. On `capped`, a Polly error or no answer within 5 seconds, the browser's `SpeechSynthesis` reads the same text in the same language.
5. "A team member will reply shortly" (f-044) is spoken like any reply.
6. Playback is unlocked within the visitor's own gesture, because browsers block sound started later, outside a tap (strictest in Safari on iPhone). On the visitor's tap of the record, send or speaker button, the page creates its one `Audio` element, resumes its `AudioContext` and plays a silent clip; that element plays every spoken reply of the session, including replies that arrive later through the poll. The `SpeechSynthesis` fallback is started the same way, with an empty utterance spoken in that tap.
7. When `play()` or `SpeechSynthesis` is still refused, the reply shows a Play button instead of failing silently; a tap on it plays the reply and unlocks playback for the rest of the session.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `save_voice_settings` | Owner, Manager | Settings | Settings | `invalid_voice` |
| `play_voice_sample` | Owner, Manager | Voice | Audio | `capped` |
| `get_voice_settings` | Owner, Manager | — | Settings and the voices of the business language | `not_allowed` |

HTTP endpoints, public: `/_/api/webchat/voice`, `/_/api/webchat/speak`.

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `config` `webchat_voice_enabled`, `natural_voice_name` (f-004) | `embed.js`, the chat page, `speak` | `save_voice_settings` |
| `webchat_sessions.voice_used` (f-044) | The inbox | `voice` |
| `messages.metadata.voice` (f-048) | The inbox, `speak` | `voice` |
| `ai_usage` (f-022) | f-022, Mgmt | `voice`, `speak` |

## 4. Integrations

| Service | Use | When it fails |
|---|---|---|
| Groq Whisper, through Mgmt's gateway | Speech to text | The visitor is asked to type |
| Amazon Polly neural voices, through Mgmt's gateway | Spoken replies | The browser's own voice, same language |

## 5. Security

- No audio, transcript copy or spoken answer is stored by Mybizz or the instance beyond the message text itself; Groq zero data retention and the AWS AI services opt-out apply, and the providers hold only what f-023 specification 5 states.
- No Groq or Polly key is held in the instance (f-022 rule 4).
- The public endpoints are limited per hashed network address and per conversation, so visitors cannot run up the client's voice spend; Mgmt's fair-use cap is the final limit (`adr-fair-use-limits`).

## 6. Text and languages

The notice and the chat's voice texts in the window language (f-044 rule 3); speech as rule 4.

## Links

- **Governs:** [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (the Permissions-Policy header); [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (Mgmt's cap on voice spend); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (voice settings tab); [[[default:shared-features/shared-f-020/scope]]](C:/dev/project-library-global/shared-features/shared-f-020/scope.md) (microphone permission on the chat frame); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (voice rate limits); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (voice and speak endpoints); [[[default:shared-features/shared-f-023/scope]]](C:/dev/project-library-global/shared-features/shared-f-023/scope.md); [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md); [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md).
- **Built from:** [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-045/tests]]](C:/dev/project-library-global/shared-features/shared-f-045/tests.md).
- **Topics:** AI and voice; messages; security.
