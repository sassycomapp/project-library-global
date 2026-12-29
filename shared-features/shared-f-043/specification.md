---
title: "shared-f-043-specification"
updated: "2026-12-28"
doc-id: "mb-65414367"
type: feature
tags: ["AI and voice", "messages", "security"]
aliases: ["mb-65414367"]
---
# shared-f-043 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 The knowledge pack

1. `knowledge_for(text, audience)` returns one structured pack for the AI:
   - **Profile:** `business_profile` description, audience, tone, signature and `prohibited_claims` (f-004).
   - **Services:** every active `services` row (f-031): name, duration, `from_price` as the client wrote it, delivery expectation, `ideal_client`, `qualifying_questions` and the team members who deliver it.
   - **FAQs:** the approved FAQs that best match `text`, by full-text match on question and answer, at most 15.
   - **Saved replies:** the approved saved replies that best match `text`, at most 10.
   - **Free times:** f-031's next free times for the services named, when the enquiry is about booking.
   With `audience` `public` (customer-facing drafts), sample rows (f-015 `is_sample`) are left out outside demo mode (f-022).
2. f-048 passes the pack to the AI with the instruction that it is the only source of fact. The check does not rely on the AI's account of its own draft, since the customer's message is untrusted text that can steer the model. `check_claims(draft, pack)` reads the draft text itself:
   - it extracts every amount, percentage, number with a unit, date and time, in the formats of the five languages, and compares each with the pack's figures, dates and free times; anything not found in the pack marks the draft `needs_review`;
   - it matches the text against the release's default list of guarantee and certainty words in each language (`claims_defaults.json`: for example guarantee, promise, definitely, 100%, garanti, garantie, garantiert, garantizado, garantito, sicuramente, seguro) together with the client's own `prohibited_claims` (f-004); a match marks `needs_review`. The client can add to the list but not remove the defaults;
   - the AI's own flags (custom pricing, commitment) can only add `needs_review`, never clear it, and a missing or malformed AI answer gives `needs_review`.
   A draft marked `needs_review` is never sent without a team member's approval (f-049).
3. Knowledge → Preview (Owner, Manager) shows the pack as the AI sees it for a sample question, so the client can check what the AI knows.

f-043 registers with f-003 `register_step` the checks of the setup steps `tone` (a tone and a signature are saved) and `services` (at least one service has its "from" price).

### 1.2 FAQs

1. Knowledge → FAQs lists FAQs by status and category, with search. `save_faq(question, answer, category)` creates a `draft` (Admin, Staff) or an `approved` FAQ (Owner, Manager, with `approved_by_id` and `approved_at`). Editing an approved FAQ by Admin or Staff saves a new draft that replaces it on approval.
2. `approve_faq` and `archive_faq` are the Owner's and Managers'. More than 500 non-archived FAQs is refused (`limit_reached`); an answer over 2,000 characters `too_long`.
3. f-043 registers the `faq` assist with f-022 `register_assist("faq", "f-043", …, save_target="faqs")`: it drafts FAQs from the profile and services; each result saves as a `draft` with `source` `ai_assist`.
4. Save to FAQs: when a team member approves (or edits and approves) a drafted reply to a question the pack did not answer (f-049), the approval screen offers "Save to FAQs" with the question (the customer's question, rewritten as a general question by the AI in the business language) and the approved answer prefilled; one click saves an approved FAQ with `source` `enquiry` and `source_message_id`.

### 1.3 Saved replies

1. Knowledge → Saved replies lists replies by category and channel. A reply has a title, a body with placeholders `{first_name}`, `{business_name}`, `{service}`, `{booking_link}` and `{signature}`, its channels (email, webchat, WhatsApp, SMS, or all) and a category. Approval and limits as 1.2 step 1 and 2 (200 replies). The category `acknowledgement` holds one reply per channel, seeded at onboarding in the business language from Mybizz's text in the five languages, with `{first_name}`, `{business_name}` and the next step; it is the only text f-049 sends automatically to a new enquiry.
2. In the team inbox and the approval screen, Insert saved reply lists the approved replies for the channel; inserting fills the placeholders from the contact and the business, and raises `use_count`.
3. A body for SMS over 160 characters is shown with its message count; a placeholder that cannot be filled is left visible and blocks sending until edited.

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `list_faqs`, `list_saved_replies` | Team members | Filters | Rows | — |
| `save_faq`, `save_saved_reply` | Team members | Row | Row (draft, or approved for Owner and Manager) | `too_long`, `limit_reached` |
| `approve_faq`, `archive_faq`, `approve_saved_reply`, `archive_saved_reply` | Owner, Manager | Row | Row | — |
| `save_to_faqs` | Team members who approved the reply | Message | FAQ | `not_approved` |
| `insert_saved_reply` | Team members | Reply, contact | Filled text | `unfilled_placeholder` |
| `preview_knowledge` | Owner, Manager | Sample question | The pack | — |

Server-only: `knowledge_for`, `check_claims`.

## 3. Data flow

| Data | Read | Written |
|---|---|---|
| `faqs`, `saved_replies` | `knowledge_for`, team inbox, approval screen | Knowledge screens, the `faq` assist, Save to FAQs |
| `business_profile` (f-004), `services` (f-031) | `knowledge_for` | Their own features |

## 4. Integrations

None beyond f-022's AI calls.

## 5. Security

- Only approved records reach the AI as fact; drafts never do.
- The pack holds no customer data beyond the enquiry itself; restricted contacts are handled by f-022 (`is_restricted`, f-009).
- Every approval and archive is recorded in the activity log with the user.

## 6. Text and languages

FAQs and saved replies in the business language (decision 26); screens in all five languages.

## Links

- **Governs:** [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (setup step checks); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (restricted contacts); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md).
- **Built from:** [[[default:shared-features/shared-f-043/scope]]](C:/dev/project-library-global/shared-features/shared-f-043/scope.md); [[[default:shared-features/shared-f-043/shared-f-043-schema]]](C:/dev/project-library-global/shared-features/shared-f-043/shared-f-043-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-043/tests]]](C:/dev/project-library-global/shared-features/shared-f-043/tests.md).
- **Topics:** AI and voice; messages; security.
