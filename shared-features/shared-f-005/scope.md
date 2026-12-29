---
title: "shared-f-005-scope"
updated: "2026-12-28"
doc-id: "mb-a0164411"
type: feature
tags: ["reports", "screens", "access and roles"]
aliases: ["mb-a0164411"]
---
# shared-f-005 — Scope

## Purpose

The dashboard is the team member's home page: how the business is doing today and against the previous period, what needs attention, and what has just happened. Analytics break the figures down, export them and email them on a schedule.

## Parts

f-005 has no parts.

## Rules

### Figures

1. Every figure is read from a summary table, never worked out when a page opens.
2. The summary task refreshes today's and yesterday's figures every hour, by the business's time zone. Each write is keyed by its day and runs in one transaction, so a repeated run never leaves two rows for one day.
3. A feature that counts its own records writes its figures through f-005's summary task. Whole-business daily figures of a shared feature go into `daily_summary`, each column marked with its feature. Figures per item (per service, practitioner, campaign or product), and figures of a project feature, go into a table of that feature's own.
4. Money figures are in the system currency (f-034): payments received less refunds, excluding tax, from f-032's payment records.
5. When f-015 clears sample data, or an import adds past records, the summary task works out every day those records cover again.

### Dashboard

6. The dashboard shows cards. Each card belongs to the feature named in the card table of `specification.md`, which gives each product its cards and the roles that see each.
7. A card shows the period's value, the change against the previous period of the same length as a percentage, and its trend. The periods are today, this week, this month and a custom range.
8. Staff see only cards about their own work; Customers have no dashboard (f-025).
9. The activity feed shows the latest entries of the activity log (f-001) that the user's role may see.
10. Alerts show what needs action, each with its action in one click (for example, enrol lapsed customers in a sequence). The alert task runs nightly at 02:00 by the business's time zone; each alert belongs to the feature named in the alert table. The Owner or Manager dismisses an alert.
11. Every customer named on the dashboard or in analytics links to that customer's record and communications log (f-016).

### Analytics

12. Analytics show the breakdowns of the analytics table (revenue by service and by practitioner, marketing return per campaign and landing page, statistics per channel, activity per team member), to the Owner and Manager.
13. Every analytics view exports as PDF and as CSV; each export writes an audit row.
14. An Owner or Manager may schedule a view as a report, daily, weekly or monthly. The report is emailed at 06:00 by the business's time zone, only to the user who scheduled it, and stops when that user is deactivated.

## Limits

- The sample data banner and **Clear sample data** belong to f-015.
- The accounts reports belong to f-035; Mgmt's own dashboard belongs to `mb-5-mgmt`.
- Figures per item, and figures of a project feature, are owned by that feature: service and practitioner figures by f-031, campaign figures by f-019, product figures by `mb-4-ecom-f-005-a`, membership figures by `mb-2-subs-f-051`.

## Depends on

- f-001: roles, the activity log and the audit trail.
- f-016: customer records and the communications log.
- f-018.2: sending scheduled reports.
- f-034: the system currency.
- Every feature named in the card, alert and analytics tables.

## Links

- **Governs:** [[[default:adr-global/adr-data-access-patterns]]](C:/dev/project-library-global/adr-global/adr-data-access-patterns.md) (figures read from summary tables); [[[default:adr-global/adr-real-time-and-background-tasks]]](C:/dev/project-library-global/adr-global/adr-real-time-and-background-tasks.md) (the hourly and nightly tasks).
- **Uses:** [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md) (figures worked out again after sample data is cleared); [[[default:shared-features/shared-f-025/scope]]](C:/dev/project-library-global/shared-features/shared-f-025/scope.md) (Customers use the portal, not the dashboard); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (roles, activity log and audit trail); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md) (customer records and communications log); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (sending scheduled reports); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md) (the system currency); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md); [[[default:shared-features/shared-f-035/scope]]](C:/dev/project-library-global/shared-features/shared-f-035/scope.md); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-005/tests]]](C:/dev/project-library-global/shared-features/shared-f-005/tests.md).
- **Topics:** reports; screens; access and roles.
