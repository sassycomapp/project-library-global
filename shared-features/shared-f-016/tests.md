---
title: "shared-f-016-tests"
updated: "2026-12-28"
doc-id: "mb-2b5416f0"
type: test
tags: ["testing", "contacts"]
aliases: ["mb-2b5416f0"]
---
# shared-f-016 — Acceptance tests

Shared by every product that uses f-016. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-016-AT-01 | No contacts | A booking for `Ann@Example.com ` and an enquiry from `ann@example.com` | One contact exists, with email `ann@example.com`, and both events on its timeline | 1, 2 | DM |
| f-016-AT-02 | A contact with a name | An order arrives with a different name for the same email | The name is unchanged; an `update_suggested` event is on the timeline | 2 | DM |
| f-016-AT-03 | A WhatsApp message from a known telephone number with no email | Receive it | It is matched to that contact | 2 | DM |
| f-016-AT-04 | A lead with no booking | Take the lead's first payment | Status becomes `customer`; `total_spent` and `total_transactions` rise; a refund lowers them | 3 | DM |
| f-016-AT-05 | Customers last active 30, 120 and 200 days ago | Run the nightly task | Their stages are `active`, `at_risk` and `lost` | 3 | DM |
| f-016-AT-06 | A contact with marketing consent | Set `do_not_contact`, then run every sending task | No reminder, follow-up, receipt or marketing message goes on any channel; the payment's receipt is in the portal | 4 | BR |
| f-016-AT-07 | An imported contact without marketing consent | Send a broadcast to a segment holding it | The contact is skipped | 4, 10 | BR |
| f-016-AT-08 | A contact with events and messages | Open the timeline; try to edit a note | Events and messages show in time order; no edit is offered and `add_note` adds a new note | 5 | LG |
| f-016-AT-09 | A Staff member with one booking | Open contacts | Only the booked contact opens; the contact list is refused | 7 | SC |
| f-016-AT-10 | Two contacts of one person, each with bookings | Merge them as Manager | Every booking links to the kept contact; the timelines join; the other contact is gone; the audit trail records it | 6, 8 | DM |
| f-016-AT-11 | Two contacts each with a Customer account | Merge them | Refused with `two_accounts` | 8 | DM |
| f-016-AT-12 | Contact A with `do_not_contact`, contact B with marketing consent | Merge B into A, then A into B | Both times the kept contact has `do_not_contact` true and both consent records | 8 | SC |
| f-016-AT-13 | Business time zone Europe/London, the day clocks change | Run the hourly task through the day | Lifecycle stages are recalculated exactly once that local date | 3 | DM |
| f-016-AT-14 | A contact with an invoice | Delete it as Owner | Refused with `has_records` | 9 | DM |
| f-016-AT-15 | A CSV of 100 rows, 10 matching existing contacts, 2 without email or telephone | Import it | 88 created, 10 matched, 2 refused with the reason | 10 | DM |
| f-016-AT-16 | Admin and Manager | Export a segment | Admin is refused; Manager without a fresh second factor is refused with `fresh_second_factor_needed`, then with one receives the file, and the audit trail records it | 10 | SC |
| f-016-AT-17 | A lead | Move it to an unknown stage, then to `meeting_booked` | The first is refused with `stage_invalid`; the second is recorded on the timeline and counted in `stage_moves` | 11, 12 | LG |
| f-016-AT-18 | Contacts with tags and spend | Build a segment "tag VIP and total spent over 500", preview it, save it | The preview and the saved segment hold the same contacts; the built-in segments cannot be edited | 13 | LG |
| f-016-AT-19 | A contact with bookings and payments | Run erasure (f-009) | Personal fields are emptied, notes and leads deleted, and payment records stay anonymised | 1.8 | SC |
| f-016-AT-20 | The contact screens | Open them in the five languages | Every screen text, stage and built-in segment name is in that language | — | LG |
| f-016-AT-21 | A contact created from a public form with consent `pending` | Run a broadcast; open the confirmation link; press Confirm; run the broadcast again | The first broadcast skips the contact; the GET changes nothing; after Confirm, `consent.marketing` is true with `confirmed_at` and a `consent` timeline event, and the second broadcast reaches the contact | 4 | SC |
| f-016-AT-22 | A saved segment "tag VIP"; contacts A and B with marketing consent, only B tagged VIP | Tag A, remove B's tag, then send a broadcast to the segment; in Mybizz-Ecom, also price an item on a price list for the segment | The broadcast reaches A and not B; the list price applies to A and not B | 14 | IN |
| f-016-AT-23 | Mybizz-Subs: one member each active, paused at their own request, past due and ended | Open the four member segments | Each holds only its own member | 13 | LG |

## Links

- **Built from:** [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md); [[[default:shared-features/shared-f-016/specification]]](C:/dev/project-library-global/shared-features/shared-f-016/specification.md).
- **Topics:** testing; contacts.
