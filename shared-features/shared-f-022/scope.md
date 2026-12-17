---
title: "shared-f-022-scope"
updated: "2026-12-17"
doc-id: "mb-f083cc65"
---
# shared-f-022 — Scope

## Rules

1. Every AI call on Mybizz's keys (f-022.1), and every speech-to-text and Polly voice call in every product (f-023, f-045), goes through Mgmt's AI and voice gateway (`mb-5-mgmt` f-079); no Mybizz AI or voice key is held in a client instance.
2. Mgmt counts each client's AI and voice spend and stops the calls at the fair-use hard limit; the instance then falls back as suite design section 5.2 sets out (`mb-5-mgmt` f-075, f-079).
3. AI on the client's own OpenRouter key (f-022.2) never passes through Mgmt.
