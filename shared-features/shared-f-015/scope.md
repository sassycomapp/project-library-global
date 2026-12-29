---
title: "shared-f-015-scope"
updated: "2026-12-28"
doc-id: "mb-b240cf84"
type: feature
tags: ["database", "reports", "personal data and law"]
aliases: ["mb-b240cf84"]
---
# shared-f-015 — Scope

## Purpose

A new client's instance shows every dashboard figure, report, AI assist and voice answer working from the first day, on a sample business in the client's own trade. Sample data is always marked, never reaches a real person, a payment, a public page, an export or a usage figure, and the Owner clears it with one button.

## Parts

| Part | Name | Rules |
|---|---|---|
| f-015.1 | Sample data | 1 to 8, 11, 12 |
| f-015.2 | Sample data banner | 9 |
| f-015.3 | Clear sample data | 9, 10 |

Which products use each part is in the register.

## Rules

1. Each platform application has one sample business for each trade group its concept lists (decision 29); the product's reference names them. The trade asked at registration (f-003) is one of these trade groups.
2. A sample business holds three months of activity in every business table of the product, enough that every dashboard figure, report, AI assist and voice question has a result. Its people are fictional, with `example.com` email addresses and telephone numbers from Ofcom's drama ranges (+44) in every sample business.
3. The sample businesses are part of the release: one data file per trade group in the product's App 2, holding every text in English, French, German, Spanish and Italian and every amount in GBP, EUR, USD and CAD. The files are fixed in the release and reviewed by Mybizz; nothing in an instance generates sample data.
4. The sample business of the client's trade is loaded once, when the onboarding wizard finishes (f-003), in the business language and the system currency, with its dates counted back from that day. In a demo app, f-014's nightly reset loads the product's demo trade group.
5. Every sample row is recorded in `sample_rows`; that record is the only mark of sample data.
6. Outside demo mode, nothing goes out for a sample record: no email, message, reminder, campaign, payment, shipment, calendar entry, social post or outgoing webhook.
7. Outside demo mode, no sample record appears on the public website, the shop, the customer portal, a feed or the sitemap, so no sample review, product, post or service is ever published. No AI answer to a visitor or customer (webchat, voice, WhatsApp) uses a sample row; the team's own AI assists may.
8. No sample row is counted in a usage figure (f-012) or included in the data export, the exit export (f-008) or the accounting export (f-035).
9. While sample data exists, every team screen shows a banner saying so, which cannot be dismissed. The banner and the Settings Data tab (f-008) offer the Owner **Clear sample data**.
10. Clearing deletes every recorded sample row, empties every link from a real row to a sample row, and recomputes the summaries (f-005); every row the client created stays. Before clearing, the Owner is told how many of the client's own records link to sample records and will lose that link. Clearing cannot be undone, and sample data never returns to the instance.

11. While sample data exists, every screen of the team shows it: lists, the calendar, the dashboard, reports, campaign results, the accounts screens, the AI assists and WhatsUp. The figures on those screens count the sample records together with the client's own. What leaves the application, or is seen by anyone outside the team, never holds a sample record (rules 6 to 8).
12. Each sample business holds at least one case of everything the assists, the voice questions and the morning briefing report on, as the product has it: a customer with stored messages, happy and unhappy; customers who came back and customers whose last booking or order is more than 90 days old; cancelled and missed bookings; busy and quiet days; paid, outstanding and overdue invoices; two campaigns with different click rates; leads from several sources, one of them from the day before loading; tasks due and overdue, assigned to the Owner; quotes, blog posts and reviews.

## Limits

- Which tables each product fills, and the content of each sample business, are the product's.
- The demo app and its reset are f-014's.

## Depends on

- f-003: the trade at registration; the wizard's finish.
- f-004: the `sample_set` key; f-005: summaries; f-006: the business language.
- f-008, f-012, f-018, f-032, f-035: exports, usage figures and outgoing services that leave sample rows out.

## Links

- **Uses:** [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (the trade at registration and the wizard's finish); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (the sample_set key); [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md) (summaries worked out again); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md) (the business language); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (exports leave sample rows out); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (usage figures leave sample rows out); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (nothing is emailed for a sample record); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (no payment for a sample record); [[[default:shared-features/shared-f-035/scope]]](C:/dev/project-library-global/shared-features/shared-f-035/scope.md) (accounting export leaves sample rows out); [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-015/tests]]](C:/dev/project-library-global/shared-features/shared-f-015/tests.md).
- **Topics:** database; reports; personal data and law.
