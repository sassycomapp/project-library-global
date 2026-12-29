---
title: "y-ai-scoping"
doc-id: "mb-7ae6c18f"
updated: "2026-12-25"
type: record
aliases: ["mb-7ae6c18f"]
---
# AI scoping: promises no feature folder covers

Checked 2026-12-24. Scoping: `planned-work/reinstated-ai-features/ai-1/ai-assists.md` and `ai-whatsup-voice.md`.
Paths starting `shared-f-` are under `/mnt/c/dev/project-library-global/shared-features/`.

**Result:** the six counted items of the earlier check are covered. The seventh (browsers) is still not stated. There are 2 new gaps.

**Limit of this check:** no search tool (Grep or Glob) was available, so files were found by their known paths and read. "Not found" means not found in the files named under each gap. ADR folders and most product features were not read.

## 1. The seven known items today

| # | Item | Status | Where |
|---|---|---|---|
| 1 | f-022.24 First website text has no onboarding step | **Covered** | `shared-f-003/specification.md:29` |
| 2 | f-023.11 open tasks ("to-do list") not registered | **Covered** | `shared-f-021/specification.md:65` |
| 3 | f-023.13 the four screens not registered | **Covered** | `shared-f-031/specification.md:99` (bookings), `shared-f-032/specification.md:69` (unpaid invoices), `shared-f-019/specification.md:73` (campaigns), `shared-f-030/specification.md:19` (blog editor) |
| 4 | f-023.15 no field for the referrer | **Covered** | `shared-f-016/schema.md:36` |
| 5 | f-023.39 flagged items not registered | **Covered** | `shared-f-049/specification.md:73` |
| 6 | Names reach the AI through session exchanges | **Covered** | `shared-f-023/specification.md:23` and `:34` |
| 7 | Any modern browser, not only Chrome (`ai-whatsup-voice.md:81`) | **Still open** (noted before, not counted) | `shared-f-023/scope.md:67` says PC and phone only; no rule or test in f-023 names browsers |

Smallest addition for item 7: add to `shared-f-023/tests.md` the row "f-023-AT-58 | Chrome, Edge, Safari and Firefox on a phone | Speak a question and play the answer | Speech is transcribed and the answer plays in each".

## 2. New gaps

### Gap 1: email templates the client can edit
- **Sentence:** `ai-assists.md:255` "Client-edited email templates are stored per language (`email_templates.language`)."
- **Found:** the table and the rule exist, but no feature lets anyone edit a template, and no feature reads or creates one. The table is listed under "Tables no feature owns" (`docs-platform/authoritative-schema.md:48`, `:73-87`). `specifications-global/spec-translation.md:77` repeats the promise and says the defaults are created from the phrase files; no feature does that either.
- **Searched:** specifications of f-004 (no templates tab, `:22-51`), f-016, f-017, f-018, f-019, f-021, f-024, f-031, f-032, f-040, f-043 (saved replies only, a different thing), f-049; scopes of f-004 and f-018.
- **Smallest addition:** give the table to f-018 and add one step to `shared-f-018/specification.md`: "Settings → Email lists the transactional email types (`email_templates.template_type`). The Owner or a Manager edits the subject and body of each, per language. A feature sending that type uses the active template, otherwise its default from the phrase files."

### Gap 2: a customer's name sent to the AI by the writing assists
- **Sentence:** `ai-assists.md:435` "AC-S13 — a customer's name is never sent to the AI layer" (with `:429` "no personal data beyond placeholder labels").
- **Found:** names are replaced by labels only for the sentiment summary (`shared-f-022/specification.md:49`), booking and availability insights (`:50`) and voice answers, figures and briefing (`shared-f-023/specification.md:34`). No step does it for `email_reply`, `invoice_message` or `quote_text` (`shared-f-022/specification.md:51` checks amounts only). `shared-f-022/scope.md:52` (rule 2) requires no names only for figure analysis.
- **Searched:** f-022 scope and specification, f-023 scope and specification, f-048 scope and specification, f-043 specification, `spec-security-architecture.md`, the suite decisions. No decision drops the promise.
- **Smallest addition:** in `shared-f-022/specification.md` 1.1 step 2 add: "For a team assist, `ai_request` replaces the name, email address and telephone number of every contact in `contact_ids` with labels, and puts them back in the answer."
- **Two cases the sentence cannot cover, to be stated beside that addition:** front desk drafting reads the sender's name out of the message (`shared-f-048/specification.md:40`), and spoken requests are understood from the words as said (`shared-f-023/specification.md:20`). Whether the promise means this much is a question of intent for David; the recommendation is the addition above.

## 3. Not counted: changed by a decision
- `ai-assists.md:199` (the instance records each request's cost and the heartbeat reports the total): `adr-global/adr-fair-use-limits.md:49` has Mgmt's gateway count the cost instead (`shared-f-022/specification.md:42`).

## 4. Noticed outside this task (not scoping gaps)
- `shared-f-023/specification.md:27` lets the user insert the result of a spoken assist; `shared-f-022/specification.md:48` allows copy only away from the assist's own page.
- `shared-f-022/specification.md:56` writes first website text to a "services" page; `shared-f-027/schema.md:24` has page keys `home`, `about`, `contact` and `custom` only.
