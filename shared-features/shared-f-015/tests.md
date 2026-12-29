---
title: "shared-f-015-tests"
updated: "2026-12-28"
doc-id: "mb-e4a5f7d6"
type: test
tags: ["testing", "database"]
aliases: ["mb-e4a5f7d6"]
---
# shared-f-015 — Acceptance tests

Shared by every product that uses f-015. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-015-AT-01 | Mybizz's registration page for each product | Open the trade list | It offers exactly the product's trade groups | 1 | LG |
| f-015-AT-02 | The release | Run the sample file check | Every file passes 1.1 step 3 | 2, 3 | DM |
| f-015-AT-03 | A new instance, business language French, system currency EUR | Finish the wizard | The Dashboard shows the trade's sample business in French and EUR, its latest activity dated around today, every figure filled | 2, 4 | DM |
| f-015-AT-04 | Sample data loaded | Call `load_sample_set` again | Refused; no row is added | 4, 10 | DM |
| f-015-AT-05 | Sample data loaded | Count the business rows and the `sample_rows` rows | They are equal | 5 | DM |
| f-015-AT-06 | Sample data present | Run the reminder, campaign, follow-up and payment tasks | Nothing is sent or charged for a sample record | 6 | BR |
| f-015-AT-07 | Sample data present, website live | Open the public website, shop, portal, feeds and sitemap | No sample record appears | 7 | BR |
| f-015-AT-08 | Sample data present, outside demo mode | Ask the webchat and the voice answer about services and prices | No answer names a sample service, price or review; a team AI assist can still use them | 7 | BR |
| f-015-AT-09 | Sample data present | Run the data export, the accounting export and the daily usage | No sample row is in either export; no usage figure counts one | 8 | DM |
| f-015-AT-10 | Sample data present | Open screens as Owner and as Staff | The banner shows on every screen; only the Owner sees **Clear sample data** | 9 | LG |
| f-015-AT-11 | Sample data present | Call `clear_sample_data` as Manager | Refused with `not_allowed` | 9 | SC |
| f-015-AT-12 | A real booking for a sample service | Clear sample data | Every sample row is gone, the booking stays with its service link empty, the summaries hold only real figures, the audit trail records the clear, and the banner is gone | 10 | DM |
| f-015-AT-13 | Two real bookings for sample services | Open the Clear sample data dialog | It states that 2 of the client's own records will lose their link | 10 | DM |
| f-015-AT-14 | A load that fails | Watch Mgmt | A `task_failed` event arrives; the instance works without sample data | 4 | IN |
| f-015-AT-15 | The banner, dialog and finish message | Open each in the five languages | Every text is in that language | — | LG |
| f-015-AT-16 | Sample data present, no record of the client's own | Open the dashboard, the calendar, the invoice list, a campaign's results and the profit and loss report | Each shows the sample business; none is empty | 11 | DM |
| f-015-AT-17 | Sample data present and one real invoice | Open the invoice list, then run the accounting export | The list shows the real and the sample invoices; the export holds only the real one | 8, 11 | DM |
| f-015-AT-18 | A freshly loaded sample business of each trade group | Run every assist, voice question and figure of the product, and the briefing | Each gives a result; none says that data is missing | 12 | DM |

## Links

- **Built from:** [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md); [[[default:shared-features/shared-f-015/specification]]](C:/dev/project-library-global/shared-features/shared-f-015/specification.md).
- **Topics:** testing; database.
