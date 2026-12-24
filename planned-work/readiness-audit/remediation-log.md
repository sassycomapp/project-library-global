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
| 18 | David's answers to questions 1, 2, 3, 5, 6, 7, 9, 10 and removal R3 | See `tools/b8.py`, `b9.py`; `.env` and `.pytest_cache/` added to `.gitignore` | f-004, f-016, f-026, f-031, f-035, f-036, register, `stripe-config`, Mybizz-FDA documents and feature list, Mybizz-Subs f-051 and architecture reference, 10 app folders | `fcheck.py`, `parts.py`: no new line; `mb-doc-check.py` clear on global, FDA, Subs |
| 19 | Answer to question 4: the gateway's dollar rate was typed by hand | f-079 fetches HMRC's monthly rate; hand entry (`set_exchange_rate`) replaced; one test added | Mgmt f-079 | `fcheck.py`; `mb-doc-check.py` clear on Mgmt |
| 20 | "Mybizz invoice" read as Mybizz billing a client's customers | Reworded: the invoice is the client's, to its customer (Glossary: Client, Customer) | Mybizz-Subs f-051; Mybizz-Subs feature list | `mb-doc-check.py` clear on Subs |
| 21 | A second acknowledgement switch with no described purpose (question 11) | `legal_compliance_enabled` and its date removed, approved by David on 2026-12-24 | f-004 schema | Search: no other use; `mb-doc-check.py` clear on global |
| 22 | Upload of existing members promised and designed nowhere (question 8) | Upload with a "paid up to" date added: rule 10, function, column, two tests | Mybizz-Subs f-051; Mybizz-Subs feature list | `fcheck.py`: no new line; `mb-doc-check.py` clear on Subs |
| 23 | Uploaded members recorded no agreement to terms or renewal (question 12) | The team confirms before an upload; logged; one test | Mybizz-Subs f-051 | `mb-doc-check.py` clear on Subs |
| 24 | No boxes for a time an uploaded box member had paid ahead (question 13) | Boxes made for each prepaid period still to start; one test | Mybizz-Subs f-051 | `mb-doc-check.py` clear on Subs |
| 25 | David asked that the client is told how boxes for paid-ahead time are dated | Notice on the upload screen at every upload; one test | Mybizz-Subs f-051 | `mb-doc-check.py` clear on Subs |
| 26 | An uncommitted edit of 2026-12-16 in the Mybizz-CS config named the management app "Mgmt" without its "App 5" number | Both names stated, as the other documents do | `mb-3-cs-app1` config | Search of all uses |
| 27 | Mybizz-Ecom website texts "in the visitor's language" against decision 26 | Business language; Stripe page language as f-006 says. See `tools/b15.py` | Mybizz-Ecom f-059 to f-062, f-064, f-069 | `mb-doc-check.py` clear on Ecom |
| 28 | Reader i, shared f-027 to f-034: manage link unsendable, late refund percentage unreachable, bank details and test marks stored nowhere, credit notes not reducing the amount due, Stripe return address, missing functions, columns and dashboard entries | See `tools/b16.py` | f-004, f-005, f-017, f-027, f-028, f-031 to f-033, `stripe-reference`, Mybizz-Ecom f-061 | `fcheck.py`: no new defect line; `mb-doc-check.py` clear on all six |
| 29 | Reader h, shared f-001 to f-009: release backup into a locked folder, old sessions passing again, trade and language lost at registration, Settings tabs missing, keys unreadable for hashing and export, missing retention, erasure and step checks | See `tools/b16.py` | f-001 to f-005, f-008, f-018, f-021, f-025, f-043, `spec-client-instance-hosting`, Mgmt f-070, f-071 | As row 28 |
| 30 | f-051 never said how a joining member's account and language are made | It calls f-001 `create_customer_account` with the browser's language (`tools/b17.py`) | Mybizz-Subs f-051 | `mb-doc-check.py` clear on Subs |
| 31 | Answer to question 14: two features deleted the financial audit log after 10 years, against the Baseline | Never deleted; held in the client's bucket after 30 days; test f-035-AT-22 now expects every row kept | f-008, f-035 | `fcheck.py`; `mb-doc-check.py` clear on global |
| 32 | Answer to question 15 and removal R5, approved by David on 2026-12-24: payment of repeated bookings unstated; "until cancelled" against a 12-month limit | A repeat is never paid up front; repeats end within 12 months; "or until cancelled" removed; two tests added (`tools/b18.py`) | f-031 | As row 31 |
| 33 | Test f-029-AT-20 had a Staff member writing blog posts, which only the Owner and Managers do | Replaced: a Staff member is refused upload and delete; removal R4, approved by David on 2026-12-24 (`tools/b19.py`) | f-029 | `fcheck.py`; `mb-doc-check.py` clear on global |
| 34 | Reader j: a guest who typed a member email was charged the segment price | On an online order the price uses the signed-in customer only | f-040, Mybizz-Ecom f-060 | `fcheck.py`: no new line; `mb-doc-check.py` clear on Ecom |
| 35 | Gift cards: recipient and message never reached the order; the code to email was not stored; cancelling credited the card twice | Columns `gift_details` added; code made when the email is sent; a taken amount returns by refund only | f-040, Mybizz-Ecom f-060, f-067 | As row 34 |
| 36 | Abandoned cart: the restore link could not be put in the email; nothing stopped the reminder after an order; the checkout email had no function | Registered merge field; `cart_recovered` exit event; `set_cart_email` | f-019, f-040, Mybizz-Ecom f-060 | As row 34 |
| 37 | Checkout and storefront: text for a separate Stripe page; order token stored nowhere; one rate key counted twice; price filter left out sales; country selector hidden | Embedded form; signed order id; own key; filter on `price_in`; selector always shown | Mybizz-Ecom f-061, f-062 | As row 34 |
| 38 | Returns: remedies could not be entered; automatic cancellations had no location or label; part withdrawal impossible; photos had no file kind; portal registration unknown | Inputs added; default location and label; `withdraw` takes lines; kind `return`; portal section | f-037, `authoritative-schema`, Mybizz-Ecom f-063 | As row 34 |
| 39 | Two price rules where one was designed; free delivery options had no column; checkout codes unlimited; product views and cart additions had no source; digital orders never completed; smaller mismatches | Lowest rule wins; `shipping_option_ids`; limit; sources named; completion at placing; `gift_card` item type, step number, error name | f-034, f-038, f-040, Mybizz-Ecom f-005-a, f-064, f-068, f-069 | As row 34 |
| 40 | Reader k, Mybizz-Ecom documents: lifecycles disagreed with the features (discount uses, statuses, placing, fulfilment, deletion); images said to be in R2; gift cards said to expire; heartbeat, connections and schema rules wrong | 19 edits in four documents (`tools/b20.py`) | Mybizz-Ecom `docs-local` | As row 34 |
| 41 | Answer to question 17: the shop policy said the collection email states how long an order is kept; the email did not | The email states the kept-until date | f-041 | `fcheck.py`; `mb-doc-check.py` |
| 42 | Answer to question 18: a typed email unlocked the member product discount | Sign-in needed; team orders use the order's contact; one test | f-040, Mybizz-Subs f-050 and feature list | As row 41 |
| 43 | Removals R6 and R7, approved by David on 2026-12-24: a tracking-update email no design sends; a project README naming two missing files | Promise removed; README status rewritten (old text in `findings/k`) | Mybizz-Ecom feature list; `dev-mb-4-ecom/README.md` | As row 41 |
| 44 | Answer to question 16: a public sale on a price-list price, lowest or both | The lower of the two; one test | Mybizz-Ecom f-064 | `fcheck.py`; `mb-doc-check.py` |
| 45 | Answer to question 19: a typed email could use a member's included sessions or a customer's package credits | Price rules run only for a signed-in customer or a team booking; one test | f-031 (covers Mybizz-Subs f-050 and Mybizz-CS f-056) | As row 44 |

| 46 | Readers l and m, Mgmt: New client never wrote the `ses` setting and its write of `r2_bucket` was refused | Both keys "Mgmt only"; New client writes them (`tools/b24.py`, as rows 47 to 55) | f-004, Mgmt f-071 | `fcheck.py`: no new line; `mb-doc-check.py` clear on global |
| 47 | Restore of Mgmt's records could never succeed, and relied on a Vault copy that does not exist | Restores while Mgmt holds no client and no registration; keys entered again and client credentials replaced | Mgmt f-070 | As row 46 |
| 48 | Exit left move and limit rows for ever; the billing row had no stated fate | Move and limit rows deleted at removal; billing row kept 10 years with the registry record | Mgmt f-070, f-071; `spec-regulatory-compliance-baseline` | As row 46 |
| 49 | Missing column and sources: previous image digest, assisted setup, credential date, purge of Paddle events | Added | Mgmt f-070, f-071, f-072, f-076 | As row 46 |
| 50 | An Enterprise test copy could not be given the backup every move needs | The rule covers client instances; the test copy is skipped | Mgmt f-072 | As row 46 |
| 51 | Mgmt's Vault had no registered names, so would refuse its keys; an instance also holds the Meta ids | Names registered in a new `schema.md` (Claude's choice of names); rule and test corrected | Mgmt f-002-a | As row 46 |
| 52 | The incident notice to instances had no way to be sent | Server function `notify_owners` | Mgmt f-077, f-080 | As row 46 |
| 53 | Descriptions of Mgmt that disagreed with its features (open issue 10): activation state, a refusal, heartbeats, fair-use frequency, key reminders, referral columns, status endpoint, storage notice, what waits if Mgmt stops, a retired document | Corrected | f-003, f-012 decision, f-013, `spec-observability`, `mybizz-schema-impact`, Mgmt concept | As row 46 |
| 54 | The Paddle task created one product at 119 pounds only | One product per Mybizz product with every price it sells; section reference; bucket task names both folders | Mgmt `planned-work` | `mb-doc-check.py` clear on global |
| 55 | Mgmt tests used BR for business rules and DM for data; `ts-catalogue` gives BR to browser tests and DM to business domains | 86 rows retagged to LG and IN; wrong legend replaced in five files; one test added for f-080 rule 9; two rule numbers corrected | Mgmt test files | `fcheck.py`: 1,636 tests, no rule without a test |
| 56 | `mybizz-schema-impact` spoke of columns listed in scope documents that are retired | Sentence removed, approved by David on 2026-12-24 (removal R8; `tools/b26.py`) | `mybizz-schema-impact` | `mb-doc-check.py` on global |
| 57 | Readers n and o, global records: the email record ordered an MX record for every client, taking over mailboxes that forwarding clients keep | MX for domain mailboxes only; SPF and DMARC conditions as f-003 (`tools/b27.py`, as rows 58 to 64) | `adr-amazon-ses-email-and-crm` | `mb-doc-check.py` clear on global |
| 58 | The required menu click handler failed on every click: Anvil passes keyword arguments only | `**event_args` in every example | Navigation record, `spec-ui-standards`, `spec-anvil-spec-table`, Mybizz-CS architecture reference and scaffold spec | `mb-doc-check.py` clear on global, CS |
| 59 | Payment records: a short event list; Stripe onboarding demanded of Mybizz-FDA; Mybizz-Subs left out; an invoice paid online taxed twice; checkout called hosted; export files said to carry rates they lack; a column type Anvil has not | Corrected against f-003, f-035, `stripe-config` and `stripe-reference` | Six records, the Stripe policy and specification | As row 58 |
| 60 | Data access examples used methods, columns and a summary table column that do not exist | Examples rewritten on the real schema; the summary example is f-031's registered function | `adr-data-access-patterns`, `docstd-globals-contract`, CS architecture reference | As row 58 |
| 61 | The single-tenant record banned `client_id` in Mgmt too, and its examples named a missing table and columns | Scope stated; examples corrected | `adr-dependency-based-not-multi-tenant` | As row 58 |
| 62 | Four documents said the Vault holds every secret but one, against decision 25 | Client keys in the Vault; platform credentials in the settings file. The scanner check is unchanged | Constraints record, `spec-anvil-platform-standards`, `ts-conformance-checks`, CS `pol-development` | As row 58 |
| 63 | Background tasks record: schedules unlike the features, a Timer that does not exist, a reference to a missing document | Corrected against f-016, f-019, f-021, f-031 and `spec-api-specification` | The record, `pol-common-aspects`, email record | As row 58 |
| 64 | Smaller: features called common that Mybizz-FDA lacks; heartbeat contents; `wrap_on` on FlowPanel; columns and tables that do not exist; prices "in pounds only"; section numbers; "provider" for practitioner; prices in other currencies set nowhere | Corrected; the Paddle task now says the US, Canadian and euro amounts are agreed with David | Eight records; Mgmt `planned-work` | `fcheck.py`: no change; `mb-doc-check.py` clear on global, CS, Mgmt |
| 65 | The form record ordered a second screen design (a swapped content panel) against the navigation record and UI standards | Removed, approved by David on 2026-12-24 (removal R10; `tools/b28.py`) | `adr-form-architecture-and-state` | `mb-doc-check.py` on global |
| 66 | The launch guide said Mybizz-FDA is sold globally; registration accepts only Mybizz's markets (f-013) | Markets named | `mybizz-live-launch-and-banking-guide` | `mb-doc-check.py` on `data-mybizz-mgt` |
| 67 | The company plan named Mybizz-FDA and Mybizz-CS only, though Mybizz-FDA's sales also pay for marketing Mybizz-Subs and Mybizz-Ecom (David, 2026-12-24) | All four products named, their plans linked, the funding sentence extended, the budget's coverage stated | `mybizz-live-business-plan` | `mb-doc-check.py` on `data-mybizz-mgt` |
| 68 | Reader p, money and integration documents: short event lists; MX record ordered for every client; a Direct Debit member active at the wrong moment; a switch to Live that could never pass; no task retried unprocessed webhooks; columns, functions, statuses and status codes that disagreed with the features | Corrected against the features; webhook retry tasks named in f-018, f-032 and f-042 (`tools/b29.py`) | f-018, f-032, f-042, five Stripe documents, the Stripe research status, the accounting, integration, API and Stripe specifications, three decision records | `mb-doc-check.py` at the end of this step |
| 69 | Reader q, hosting and security specifications: client data said to be in London (it is in Germany); scheduled tasks missing from App 3's lists; the activation runbook against the New client job; a wrong health path and status code; completed tasks never deleted | Corrected against the Mgmt and shared features; task rows added to section 6 and to the Subs, CS and Ecom architecture references; f-021 rule 18 and test AT-22, run by f-008 (`tools/b30.py`) | Eight specifications, `ts-catalogue`, f-008, f-021, three architecture references | `fcheck.py` and `mb-doc-check.py` at the end of this step |
| 70 | Reader r, interface and platform specifications: navigation and code examples that would fail; notification callables with no role check, email outside f-018, a push signature that could not be called; f-001 alone returned a refusal as data; glossary terms against the features | Corrected (`tools/b31.py`); f-001 refusals now raise, as every other function does | Six specifications, `GLOSSARY.md`, f-001 | `fcheck.py` and `mb-doc-check.py` |
| 71 | A scheduled task for future-dated notifications relied on a send time that nothing holds | Task removed, approved by David on 2026-12-24 (removal R12) | `spec-mastertemplate-notification-system` | `mb-doc-check.py` |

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
- A link that later emails carry (booking manage link) has its token stored; a link sent once stores only the hash.
- The `encryption_key` value is also written as a `secret` option, `encryption_key_value`: keyed hashes and the exit export need to read it.
- A record is marked `test_mode` only while Stripe is connected in test mode, so bank and cash records made before connecting are not hidden later.
- An invoice's amount due is its total less all its credit notes less the amount paid, never below zero.
- The cart restore link's token is stored, as the booking manage link's is, because every reminder carries it.
- `cart_recovered` fires on any online order by the contact, so no reminder follows a purchase.
- The checkout result page's token is the signed order id; nothing is stored.
- A gift card's code is made when its email is sent; only the hash is stored.
- `shipping_option_ids` was added to discounts rather than removing "and options" from the specification.
- Not checked: whether Xero, QuickBooks and Wave invoice imports accept negative lines (credit notes in f-035).
- A leaving client's billing row is kept 10 years with its registry record: a chargeback is still recorded in it after exit, and decision 34 gives one period for transaction records.
- A Mgmt database is "empty" for a restore when it holds no client and no registration.
- Mgmt's Vault names are those in `mb-5-mgmt-f-002-a/schema.md`.
- Where a global record and an audited feature folder disagreed on a technical point, the feature folder was followed.
- Unprocessed webhook rows are retried by their owner: `retry_stripe_events` (f-032), `retry_ses_events` (f-018), `retry_easyship_events` (f-042), every 5 minutes.
- A switch of Stripe mode asks for that mode's restricted key and publishable key.
- A refused call raises its error code; no function returns `success` False.
- "Project" and "product" both name the four applications (nomenclature).
- A completed task is deleted by the nightly storage run 90 days after completion (Baseline).
- A wrong example inside a record is rewritten; a whole section or statement is removed only with David's yes.
