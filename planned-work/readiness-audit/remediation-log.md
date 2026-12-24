---
title: "remediation-log"
updated: "2026-12-24"
doc-id: "mb-0a1bdebb"
---
# Readiness audit — remediation log

Every correction made so far. The exact old and new text is in `tools/b1.py`, `tools/b2.py` and, for added columns, `tools/cols.py`. Rows 1 to 12 were committed by David on 2026-12-23.

| No. | Issue and cause | Correction | Files | Check |
|---|---|---|---|---|
| 1 | Seven adaptation folders had no tests or readme | Added both: 34 written tests | The seven `-a` folders | `fcheck.py`: no rule without a test |
| 2 | The two feature standards disagreed on `schema.md` | It exists only when a feature owns a table or registers a setting; otherwise the readme says so | Both standards; readmes of f-053, f-054, f-058, f-061, f-062, f-069 | `fcheck.py` |
| 3 | A rename turned "provider" into "practitioner" in two places | Restored "provider" | f-048 schema; Mybizz-CS business requirements | Search of all uses |
| 4 | Portuguese still allowed for email templates | Five languages | `authoritative-schema.md` | Read against `adr-supported-languages` |
| 5 | Setting keys missing or in a wrong category; `product_description` assist not listed | Added or corrected | f-004 schema; f-022 specification | `fcheck.py` |
| 6 | 23 tables without `created_at`; edited tables without `updated_at` | Columns added, none removed | 8 shared schemas, 11 Mgmt schemas | `fcheck.py` rerun |
| 7 | Mgmt used a `config` table no document defined; two links named no table | Table defined in f-070; links point to `servers` | Mgmt f-070, f-071, f-073 | `fcheck.py` rerun |
| 8 | Two alerts missing from the alert list | Added | f-005 specification | Read against f-026 and f-033 |
| 9 | The Vault refused the keys of f-022, f-031, f-042, f-046 and f-047: names not registered | Names registered. The names for f-022, f-031 and f-042 are Claude's choice: those features named none | f-002 schema | Not rechecked |
| 10 | The website chat broke the general rate limit | An endpoint may set its own limit; the chat has one | f-009, f-044, `spec-security` | Not rechecked |
| 11 | Front desk contradictions (43 edits, items 9 and 10 included) | See `tools/b1.py` | f-002, f-004, f-009, f-012, f-016, f-018, f-031, f-043 to f-049, `spec-security`, Mybizz-FDA documents and feature list | Not rechecked |
| 12 | Demo sign-in code blocked; WhatsUp written for WhatsApp; referral banner on the wrong emails; quote acceptance not recorded; lead source lost; names sent to the AI; follow-ups never started (13 edits) | See `tools/b2.py` | f-014 to f-018, f-021, f-023, f-048 | Not rechecked |
| 13 | Reader b, shared f-010 to f-018 and f-032: missing event types, contact sources, roles, errors, columns, functions and references | See `tools/b3.py` and `b4.py` | f-003, f-010, f-012 to f-019, f-032, `adr-tiers-model`, `spec-client-instance-hosting` | `fcheck.py`, `parts.py`; `mb-doc-check.py` clear on global |
| 14 | Reader c, shared f-019 to f-026: onboarding jobs with no caller, voice screens and questions never registered, names and numbers reaching the AI, bucket folders, roles, a referrer with no field | See `tools/b3.py` | f-003 to f-005, f-008, f-016, f-019, f-021 to f-025, f-030 to f-032, f-040, f-049, Mybizz-Subs f-051 | As row 13; `mb-doc-check.py` clear on Mybizz-Subs |
| 15 | A daily summary would overwrite the live campaign and lead form counts; a fallback for products without f-048, which do not exist | Removed, approved by David on 2026-12-24 (`tools/b5.py`) | f-019, f-020, f-025 specifications | Search: no other mention; `mb-doc-check.py` clear on global |
| 16 | Reader e, shared f-035 to f-042: exports without credit notes and chargebacks, booking withdrawal with no handler, payment-link orders with no invoice, downloads, courier service, acceptance retention, link targets, roles | See `tools/b6.py`; f-036 test AT-15 now cites rules 4 and 8 | f-001, f-008, f-026, f-031, f-032, f-035 to f-042, `authoritative-schema`, `docstd-feature-organisation`, `statutory-justification-register` | `fcheck.py`: no rule without a test; `mb-doc-check.py` clear on global |
| 17 | Reader g, Mybizz-Subs and Mybizz-CS: price rule without the booking time, work order missing before payment, unregistered contact links, events, cards and triggers, visitor language against decision 26 | See `tools/b7.py` | f-001, f-005, f-024, f-031; Mybizz-Subs f-050 to f-053 and documents; Mybizz-CS f-054 to f-058; Mybizz-Subs feature list in `data-mybizz-mgt` | `fcheck.py`; `mb-doc-check.py` clear on global, Subs, CS |

On 2026-12-24 `fcheck.py` and `parts.py` were rerun over the current files: no new defect. That does not recheck the wording of rows 9 to 12 against other documents, and `mb-doc-check.py` has not been rerun by the audit.

## Technical decisions

- Staff see only their own enquiries in the inbox, as f-016 rule 7 and f-049 rule 8 already say.
- Webchat has its own Settings tab for Owner and Manager, as f-044 says.
- Missing `research.md` files do not block the done test (section 6 of `docstd-feature-scoping`); outside research needs David's agreement.
- Date columns: every table has `created_at`, and `updated_at` where rows are edited, per `authoritative-schema.md`; added, never removed.
- Mgmt's `config` table is defined in f-070 because the register gives Mgmt no f-004.
- Follow-up clock: f-048 calls f-021 `start_followup` after a send that is not itself a follow-up.
- A `webform` enquiry creates a contact with source `enquiry`, which f-016 already allows.

- Orders waiting to be shipped are registered with f-023 by f-040, not by Mybizz-Ecom f-062, which is the storefront.
- Voice screen keys: `bookings` (f-031), `invoices` (f-032), `campaigns` (f-019), `blog_editor` (f-030).
- `contacts.source` gains `membership` and `cart`, not `webform`.
- Payment failures stay named in the Mgmt visibility decision, marked as coming from Paddle.
- A link column whose target table a product does not apply is left out of that product's table (`authoritative-schema`, Rules).
- `sells_to` starts as `both` outside Mybizz-Ecom, so consumer protections apply unless a company is checked.
- Acceptances of f-037's three boxes are kept 10 years.
- A Mybizz-CS work order is cancelled by cancelling its order: f-040 has no single-line cancellation.
- Not checked: whether Xero, QuickBooks and Wave invoice imports accept negative lines (credit notes in f-035).
