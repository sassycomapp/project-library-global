---
title: "shared-f-005-specification"
updated: "2026-12-28"
doc-id: "mb-80220979"
type: feature
tags: ["reports", "screens", "database", "messages"]
aliases: ["mb-80220979"]
---
# shared-f-005 — Specification

Rule numbers are those of `scope.md`.

## 1. Behaviour

### 1.1 The summary task

1. One scheduled task, `hourly_run`, runs every hour in UTC (Anvil schedules run in UTC). Each run calls `refresh_summaries`, which, for today and yesterday by the business's time zone, calls each registered summary function and writes the result (rules 2 and 3).
2. In the same run, the task calls `refresh_alerts` (1.3) when the business's local hour is 02 or later, and `send_scheduled_reports` (1.4) when it is 06 or later, each only if no run is recorded for that local date in `config` key `dashboard_last_runs` (f-004). A clock change therefore never runs either twice, and never skips it when the local hour 02 does not exist that night.
3. A feature registers its function with `register_summary(feature, fn, target)`. `target` is `daily_summary` (the function returns the feature's columns for the day) or the feature's own table (the function writes its rows for the day, keyed by day and item, in one transaction).
4. `recompute_days(first_day, last_day)` runs the same functions for every day of a range, as a background task, after f-015 clears sample data or an import adds past records (rule 5).
5. A function that fails is logged and retried at the next run; the other functions' figures are still written.

### 1.2 Dashboard cards

The order of the table is the order on the dashboard. ✔: the product has the card. "Own" means a Staff member sees the card for their own work only.

| Key | Card | Feature | Roles | mb-1-fda | mb-2-subs | mb-3-cs | mb-4-ecom |
|---|---|---|---|---|---|---|---|
| `revenue` | Revenue | f-032 | Owner, Manager | | ✔ | ✔ | ✔ |
| `bookings` | Bookings made | f-031.1 | Owner, Manager, Admin; Staff own | ✔ | ✔ | ✔ | |
| `show_rate` | Show rate | f-031.1 | Owner, Manager | ✔ | ✔ | ✔ | |
| `new_contacts` | New contacts | f-016 | Owner, Manager, Admin | ✔ | ✔ | ✔ | ✔ |
| `enquiries` | Enquiries by channel | f-048 | Owner, Manager, Admin | ✔ | ✔ | ✔ | ✔ |
| `response_time` | Answered within 5, 15 and 60 minutes | f-048 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `follow_ups` | Follow-ups sent | f-021.1 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `stage_moves` | Stage movement | f-016 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `approvals` | Drafts approved without major edit | f-049 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `ai_outcomes` | AI successes and failure reasons | f-022.1, f-022.2 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |
| `errors` | Channel and backup errors | f-008, f-044 to f-047 | Owner | ✔ | ✔ | ✔ | ✔ |
| `members` | Active, new, paused and ended members | f-051 | Owner, Manager | | ✔ | | |
| `recurring_revenue` | Monthly recurring revenue | f-051 | Owner | | ✔ | | |
| `member_payments` | Overdue members, failed and recovered payments | f-051 | Owner, Manager | | ✔ | | |
| `product_sales` | Units sold, top products and returns | `mb-4-ecom-f-005-a` | Owner, Manager | | | | ✔ |
| `today` | Today's bookings | f-031.1 | Owner, Manager, Admin; Staff own | ✔ | ✔ | ✔ | |
| `tasks` | Open tasks | f-021.2 | Owner, Manager, Admin; Staff own | | ✔ | ✔ | ✔ |
| `comments` | Comments awaiting approval | f-030 | Owner, Manager | | ✔ | ✔ | ✔ |

1. A card is registered by its feature with `register_card(key, feature, roles, read_fn)`.
2. A figure card reads `daily_summary` or its feature's own table for the period and the previous period (rule 7). `today` and `tasks` are lists, read through their feature's paged function, at most 20 rows.
3. `get_dashboard(period, start, end)` returns the cards the user's role may see, in order, each with its value, previous value, percentage change and daily trend.

### 1.3 Alerts

| Key | Alert | Feature | Action | Products |
|---|---|---|---|---|
| `lapsed_customers` | Customers with no booking or order for 90 days | f-016 | Enrol them in a sequence (f-019) | mb-2-subs, mb-3-cs, mb-4-ecom |
| `unanswered_enquiries` | Enquiries unanswered for over 24 hours | f-048 | Open the action queue (f-049) | All |
| `overdue_invoices` | Invoices past due | f-032 | Open the overdue invoices | mb-2-subs, mb-3-cs, mb-4-ecom |
| `high_unsubscribe` | A campaign whose unsubscribe rate in 7 days passed 2% | f-019 | Open the campaign | mb-2-subs, mb-3-cs, mb-4-ecom |
| `failed_member_payments` | Membership payments failed and not recovered | f-051 | Open the members concerned | mb-2-subs |
| `tax_country_mismatch` | Paid sales whose billing or shipping country differs from the confirmed one | f-033 | Open the sales concerned | mb-2-subs, mb-3-cs, mb-4-ecom |
| `policy_values_changed` | Published policies whose filled-in values have changed | f-026 | Open the policies to review and publish again | All |
| `reviews_awaiting` | Reviews awaiting approval | f-024 | Open the reviews | mb-2-subs, mb-3-cs, mb-4-ecom |
| `image_limit` | Images at 80% of the plan's limit | f-029 | Open the media library | mb-2-subs, mb-3-cs, mb-4-ecom |
| `exchange_rates_stale` | No new exchange rate for 3 days | f-034 | Open the currency settings | mb-2-subs, mb-3-cs, mb-4-ecom |
| `dispute_open` | A Stripe dispute awaiting a response | f-036 | Open the dispute | mb-2-subs, mb-3-cs, mb-4-ecom |
| `low_stock` | Variants at or below their low-stock threshold | f-039 | Open the stock list | mb-2-subs, mb-3-cs, mb-4-ecom |
| `uncollected` | Collections ready longer than the collection days | f-041 | Open the orders concerned | mb-2-subs, mb-3-cs, mb-4-ecom |
| `easyship_webhook` | Easyship's webhook may be switched off | f-042 | Open the shipping settings | mb-2-subs, mb-4-ecom |
| `consumer_refund_due` | A consumer refund still unpaid | f-037 | Open the orders concerned | mb-2-subs, mb-3-cs, mb-4-ecom |
| `refund_due` | A cancellation refund due within 4 days | `mb-4-ecom` f-063 | Open the returns | mb-4-ecom |

1. A feature registers an alert with `register_alert(key, feature, check_fn)`. `refresh_alerts` runs at 02:00 by the business's time zone, from `hourly_run` (1.1 step 2); each check returns the records concerned, and the task writes or updates one open row per key in `dashboard_alerts`.
2. An alert closes by itself when its check returns nothing; `dismiss_alert` closes it until its records change.

### 1.4 Analytics

| Key | View | Feature | Products |
|---|---|---|---|
| `revenue_by_service` | Bookings, completion rate and, where the product takes payments, revenue by service | f-031.1 | mb-1-fda, mb-2-subs, mb-3-cs |
| `revenue_by_practitioner` | Bookings and, where the product takes payments, revenue by practitioner | f-031.1 | mb-1-fda, mb-2-subs, mb-3-cs |
| `marketing_return` | Revenue against sends and clicks per campaign and landing page; top lead sources by revenue | f-019, f-028 | mb-2-subs, mb-3-cs, mb-4-ecom |
| `channels` | Enquiries, response times and outcomes per channel | f-048 | All |
| `team_activity` | Actions per team member | f-001 | All |
| `product_performance` | Sales, returns, views and cart additions per product | `mb-4-ecom-f-005-a` | mb-4-ecom |

1. `get_analytics(view, start, end)` reads the view's summary table only.
2. `export_view(view, start, end, format)` returns a PDF or CSV file and writes the audit row (rule 13).
3. `schedule_report(view, frequency)` saves a row in `report_schedules`; `send_scheduled_reports` runs at 06:00 by the business's time zone, from `hourly_run` (1.1 step 2), and emails each due report as a PDF from the default sender address (f-018.2), in the user's language (rule 14).

## 2. Server functions

| Function | Roles | Inputs | Result | Errors |
|---|---|---|---|---|
| `get_dashboard` | Owner, Manager, Admin, Staff | `period` (`today` / `week` / `month` / `custom`), `start`, `end` | The cards of 1.2 the role may see | `not_allowed`, `bad_range` |
| `get_activity_feed` | Owner, Manager, Admin, Staff | `cursor` | 20 activity log entries the role may see | `not_allowed` |
| `get_alerts` | Owner, Manager | — | The open alerts | `not_allowed` |
| `act_on_alert` | Owner, Manager | `alert`, `choice` | The action's result | `not_allowed`, `alert_closed` |
| `dismiss_alert` | Owner, Manager | `alert` | — | `not_allowed` |
| `get_analytics` | Owner, Manager | `view`, `start`, `end` | The view's rows | `not_allowed`, `unknown_view`, `bad_range` |
| `export_view` | Owner, Manager | `view`, `start`, `end`, `format` (`pdf` / `csv`) | A file | `not_allowed`, `unknown_view` |
| `schedule_report` | Owner, Manager | `view`, `frequency` (`daily` / `weekly` / `monthly`) | — | `not_allowed`, `unknown_view` |
| `cancel_report` | Owner, Manager | `schedule` | — | `not_allowed`, `not_yours` |
| `list_reports` | Owner, Manager | — | The caller's scheduled reports | `not_allowed` |

Server-only functions:

| Function | Used by | Does |
|---|---|---|
| `register_summary`, `register_card`, `register_alert`, `register_view` | The features named in 1.2 to 1.4 | Registration |
| `hourly_run` | Scheduled task, hourly in UTC | 1.1 steps 1 and 2 |
| `refresh_summaries` | `hourly_run` | 1.1 step 1 |
| `recompute_days(first_day, last_day)` | f-015, imports | 1.1 step 4 |
| `refresh_alerts` | `hourly_run`, at local 02:00 | 1.3 |
| `send_scheduled_reports` | `hourly_run`, at local 06:00 | 1.4 step 3 |

The activity feed shows: an Owner every entry; a Manager every entry except those on the Vault, the payment gateway and financial settings; an Admin the entries on contacts and bookings; Staff the entries on their own bookings and the records assigned to them.

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| `daily_summary` | `get_dashboard`, `get_analytics` | `refresh_summaries`, `recompute_days` |
| `config` key `dashboard_last_runs` (f-004) | `hourly_run` | `hourly_run` |
| `dashboard_alerts` | `get_alerts` | `refresh_alerts`, `dismiss_alert`, `act_on_alert` |
| `report_schedules` | `send_scheduled_reports` | `schedule_report`, `cancel_report` |
| Each feature's own figures table (f-031, f-019, `mb-4-ecom-f-005-a`) | `get_dashboard`, `get_analytics` | That feature's registered summary function |
| `activity_log` (f-001) | `get_activity_feed` | Every export (`report_exported`) |

## 4. Integrations

- Amazon SES through f-018.2, for scheduled reports.
- PDF files made with Anvil's PDF rendering on the server.

## 5. Security

- **Role scope:** as 1.2 and section 2; Staff "own" cards and lists filter on the server by the signed-in user.
- **Fresh second factor:** none.
- **Audited:** every export and every scheduled report sent.
- **Data leaving the instance:** a scheduled report goes only to its own user's address, never to an address typed in.

## 6. Text and languages

Every card, alert, view, label, tooltip, help video, message, export and scheduled report of f-005 exists in English, French, German, Spanish and Italian, in the user's language. Numbers, dates and money follow the user's language and the system currency.

## Links

- **Governs:** [[[default:adr-global/adr-data-access-patterns]]](C:/dev/project-library-global/adr-global/adr-data-access-patterns.md) (figures read from summary tables); [[[default:adr-global/adr-real-time-and-background-tasks]]](C:/dev/project-library-global/adr-global/adr-real-time-and-background-tasks.md) (the hourly task); [[[default:adr-global/adr-timezone-utc-storage-display-conversion]]](C:/dev/project-library-global/adr-global/adr-timezone-utc-storage-display-conversion.md) (days and run times by the business's time zone); [[[default:specifications-global/spec-client-app-and-deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md) (scheduled tasks every App 3 holds); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (every callable server function); [[[default:security-global/threat-models/sec-data-exfiltration-bulk-export]]](C:/dev/project-library-global/security-global/threat-models/sec-data-exfiltration-bulk-export.md) (exports and scheduled reports); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts and reports in five languages).
- **Uses:** [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (the one hourly task, run in UTC); [[[default:anvil-docs/server/background-tasks/defining-and-running]]](C:/dev/project-library-global/anvil-docs/server/background-tasks/defining-and-running.md) (working out past days again); [[[default:anvil-docs/other-concepts/creating-pdf-files/quickstart]]](C:/dev/project-library-global/anvil-docs/other-concepts/creating-pdf-files/quickstart.md) (PDF exports and reports); [[[default:anvil-docs/data-tables/transactions]]](C:/dev/project-library-global/anvil-docs/data-tables/transactions.md) (each day's figures written once); [[[default:anvil-docs/workflows/dealing-with-timezones]]](C:/dev/project-library-global/anvil-docs/workflows/dealing-with-timezones.md) (local days from UTC times); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (revenue and overdue invoices); [[[default:shared-features/shared-f-031/scope]]](C:/dev/project-library-global/shared-features/shared-f-031/scope.md) (booking cards); [[[default:shared-features/shared-f-048/scope]]](C:/dev/project-library-global/shared-features/shared-f-048/scope.md) (enquiry cards and alert); [[[default:shared-features/shared-f-021/scope]]](C:/dev/project-library-global/shared-features/shared-f-021/scope.md) (follow-ups and tasks); [[[default:shared-features/shared-f-049/scope]]](C:/dev/project-library-global/shared-features/shared-f-049/scope.md) (approvals); [[[default:shared-features/shared-f-022/scope]]](C:/dev/project-library-global/shared-features/shared-f-022/scope.md) (AI outcomes); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md) (backup errors); [[[default:shared-features/shared-f-044/scope]]](C:/dev/project-library-global/shared-features/shared-f-044/scope.md) (webchat errors); [[[default:shared-features/shared-f-045/scope]]](C:/dev/project-library-global/shared-features/shared-f-045/scope.md) (voice errors); [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md) (WhatsApp errors); [[[default:shared-features/shared-f-047/scope]]](C:/dev/project-library-global/shared-features/shared-f-047/scope.md) (SMS errors); [[[default:shared-features/shared-f-030/scope]]](C:/dev/project-library-global/shared-features/shared-f-030/scope.md) (comments); [[[default:shared-features/shared-f-019/scope]]](C:/dev/project-library-global/shared-features/shared-f-019/scope.md) (campaigns alert); [[[default:shared-features/shared-f-033/scope]]](C:/dev/project-library-global/shared-features/shared-f-033/scope.md) (tax country alert); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md) (policy alert); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md); [[[default:shared-features/shared-f-015/scope]]](C:/dev/project-library-global/shared-features/shared-f-015/scope.md); [[[default:shared-features/shared-f-016/scope]]](C:/dev/project-library-global/shared-features/shared-f-016/scope.md); [[[default:shared-features/shared-f-024/scope]]](C:/dev/project-library-global/shared-features/shared-f-024/scope.md); [[[default:shared-features/shared-f-029/scope]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md); [[[default:shared-features/shared-f-036/scope]]](C:/dev/project-library-global/shared-features/shared-f-036/scope.md); [[[default:shared-features/shared-f-039/scope]]](C:/dev/project-library-global/shared-features/shared-f-039/scope.md); [[[default:shared-features/shared-f-041/scope]]](C:/dev/project-library-global/shared-features/shared-f-041/scope.md); [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md); [[[default:shared-features/shared-f-037/scope]]](C:/dev/project-library-global/shared-features/shared-f-037/scope.md); [[[default:shared-features/shared-f-028/scope]]](C:/dev/project-library-global/shared-features/shared-f-028/scope.md); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md).
- **Built from:** [[[default:shared-features/shared-f-005/scope]]](C:/dev/project-library-global/shared-features/shared-f-005/scope.md); [[[default:shared-features/shared-f-005/shared-f-005-schema]]](C:/dev/project-library-global/shared-features/shared-f-005/shared-f-005-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-005/tests]]](C:/dev/project-library-global/shared-features/shared-f-005/tests.md).
- **Topics:** reports; screens; database; messages.
