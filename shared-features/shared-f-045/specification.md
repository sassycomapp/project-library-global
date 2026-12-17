---
title: "shared-f-045-specification"
updated: "2026-12-17"
doc-id: "mb-1243d8c8"
---
# shared-f-045 — Specification

- The microphone records in the browser; the audio is sent to the instance, which sends it to Groq Whisper for transcription and discards the audio.
- The reply is spoken in the language of the client's application, by Amazon Polly in the voice the client chose; if Polly does not answer or the AI and voice cap is reached, the browser's `SpeechSynthesis` speaks it in the same language (suite design section 5.2).
- The instance reaches Groq and Amazon Polly only through Mgmt's AI and voice gateway (`mb-5-mgmt` f-079), which holds Mybizz's keys and counts the usage; no Mybizz Groq or Polly key is held in the instance.
- No voice is ever cloned or imitated (Hard Rule 12).
