---
title: "spec-observability"
doc-id: "mb-3d23160a"
updated: "2026-12-28"
type: specification
tags: ["hosting", "reports"]
aliases: ["mb-3d23160a"]
---
# Observability Requirements

**Scope:** Project-agnostic. Applies to any Anvil.works project requiring structured observability
using strictly Anvil-native facilities — no external monitoring infrastructure (Prometheus,
Grafana, Datadog).

---

## 1. Application-Level Observability via Data Tables

Anvil-hosted deployments without access to external monitoring infrastructure use Anvil Data
Tables as the observability store. Each instance pushes a heartbeat summary of these tables to the management application on a schedule; the management application never polls instances. Its HTTP endpoints on each instance remain for control (suspend, notify) and on-demand checks. There is no separate metrics pipeline.

**Three canonical log tables:**

| Table | Purpose | Retention |
|---|---|---|
| `health_log` | Heartbeat pings, uptime indicators | Rolling window |
| `activity_log` | Business-level operation events (who did what, when) | f-001 |
| `error_log` | Uncaught exceptions, stack traces, error context | Rolling window |

All three are written by server functions only. No client-side code writes to log tables.

---

## 2. Structured Logging Standard for Anvil Server Functions

Every server function logs using Python's `logging.getLogger(__name__)`. Messages use
JSON-structured format with these required fields:

| Field | Type | Description |
|---|---|---|
| `timestamp` | ISO 8601 | When the event occurred |
| `level` | string | DEBUG / INFO / WARNING / ERROR / CRITICAL |
| `function` | string | `__name__` of the calling server function |
| `error_type` | string | Exception class name (empty for non-error) |
| `error_message` | string | Exception message (empty for non-error) |
| `user_id` | string | `anvil.users.get_user()` identifier |
| `request_id` | string | UUID generated per request for correlation |

**Additional rules:**
- Log function entry and exit at DEBUG level, with argument names and row ids only, never argument values
- Log any external API call at INFO level (including duration)
- Log any caught-then-re-raised exception at ERROR level
- Do NOT log user credentials, API keys, or PII in any log message

---

## 3. Pre-Computed Business Metrics in Summary Tables

Anvil Data Tables do not support complex aggregation queries (GROUP BY, SUM across large
row sets with acceptable performance). Complex business metrics are computed by scheduled
background tasks and stored in summary Data Tables.

**Pattern:**

1. A Scheduled Task runs at the required interval (hourly, daily)
2. The task queries source tables, performs aggregation server-side
3. Results are written to a summary table (f-005 scope rule 3)
4. Dashboards and reports read from the summary table — never compute on-demand

**Example:** Daily revenue is not queried from `payments` on every dashboard load. The hourly
dashboard run writes the day's `total_revenue` to `daily_summary`, and the dashboard reads that row.


---

## 4. Platform Checks Run by the Management Application

The management application (Mgmt) runs these checks for every client instance and tells the developer the result ([[[default:adr-global/adr-observability-architecture]]](C:/dev/project-library-global/adr-global/adr-observability-architecture.md)):

| Check | Source | Frequency | Threshold | Message |
|---|---|---|---|---|
| Heartbeat age | Each instance's heartbeat | Continuous | More than 30 minutes old, for an active client | Status endpoint reports a fault |
| Container memory | The provisioning runner's server report | On each alert | 80% of the container's memory | Container resize, or a message at 2 GiB; for an Enterprise client's fixed 8 GiB container, a message ([[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md)) |
| Database size | Heartbeat | Every 15 minutes | Warning at 1 GiB; hard limit at 2 GiB | Client and developer ([[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md)) |
| AI and voice spend | Mgmt's AI and voice gateway (`mb-5-mgmt` f-079) | Every 15 minutes | Warning at £5.60; stop at £16.80 a month | Client and developer |
| Data transfer | The provisioning runner's server report | Every 15 minutes | Warning at 150 GB; limit 500 GB a month | Client and developer |
| Email volume | Each instance's daily usage figures | Daily | The limits of `adr-fair-use-limits` | Client and developer |
| Email reputation | Amazon SES | Every 15 minutes | A reputation finding; sending paused | Client and developer |
| Client's Cloudflare storage | Cloudflare API, in the client's account | Daily | Notice at 8 GB | Client and developer |
| Domain and certificate | DNS and the client's website | Daily | Not resolving, certificate invalid, or registration expiring within 30 days | Client and developer |
| Nightly copy | The client's R2 bucket | Daily | Missing, out of date or implausibly small | Developer |
| Restore drill | A scratch instance on the client's own server | Monthly | Row counts differ from the copy's manifest | Developer |

**The status endpoint.** The management application publishes a status endpoint that reports a fault when the application itself fails, when any heartbeat check fails whose alert has not been marked handled, or when an immediate message to the developer has been unsent for 30 minutes. One UptimeRobot check calls it every 5 minutes and emails the developer on a fault.

## Links

- **Governs:** [[[default:adr-global/adr-observability-architecture]]](C:/dev/project-library-global/adr-global/adr-observability-architecture.md) (the decision); [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (the limits checked).
- **Uses:** [[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md) (memory alerts); [[[default:anvil-docs/data-tables/data-tables-in-code]]](C:/dev/project-library-global/anvil-docs/data-tables/data-tables-in-code.md) (logging to tables); [[[default:anvil-docs/editor/app-logs/_index]]](C:/dev/project-library-global/anvil-docs/editor/app-logs/_index.md) (server logs); [[[default:anvil-docs/other-concepts/error-reporting]]](C:/dev/project-library-global/anvil-docs/other-concepts/error-reporting.md) (error handling).
- **Topics:** hosting; reports.
