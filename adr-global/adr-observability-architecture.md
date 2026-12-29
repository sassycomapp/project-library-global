---
title: "adr-observability-architecture"
doc-id: "mb-d5da852f"
updated: "2026-12-28"
type: decision
tags: ["hosting", "reports"]
aliases: ["mb-d5da852f"]
---
# `observability-architecture` ADR — Observability Architecture

**Status:** Confirmed  

---

## Context

The platform requires visibility into the health, activity, and status of up to 100 client instances from a single view in Mgmt. External monitoring tools (Prometheus, Grafana) were considered.

### The Platforms' Own Monitoring

- **The provisioning runner**, on each application server: each container's logs, memory use and data transfer, and the server's disk; and **Ubicloud**, for the database service's metrics ([[[default:specifications-global/spec-client-instance-hosting|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md)).
- **Anvil**, for Apps 1, 2, 3 and 5: App Logs, CPU and Memory Usage tabs, and Profiling and Tracing tools.

These tools are valuable for diagnosing individual app issues. They are not suitable as the primary monitoring solution for this platform because:

- They are **per-app** — viewing 100 client instances means opening 100 separate containers
- They provide **no view of the application's own health** — bookings, payments, background task results
- They have **no application-level alerting** — no notification when a client's payments fail or its heartbeat goes silent

---

## Decision

Client instance observability is achieved through **application-level metrics** written to each client's own Data Tables and pushed to mb-5-mgmt in its heartbeats.

mb-5-mgmt is the consolidated observability layer — the platform's equivalent of a monitoring dashboard.

### What Client Instances Write

Master_template includes server-side logic that writes key events and metrics to designated tables within the client instance:

| Event type | Trigger | Written to |
|---|---|---|
| Health heartbeat | Scheduled background task | `health_log` table |
| Background task completion/failure | On task end | `activity_log` table |
| Payment event | On payment success/failure | `activity_log` table |
| Vault access | On every Vault open | `activity_log` table (existing, [[[default:adr-global/adr-payment-security-boundary-vault\|Payment Security Boundary Vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md) ADR) |
| Error threshold exceeded | On unhandled exception | `error_log` table |
| Session activity | On user login/logout | `activity_log` table |

### What mb-5-mgmt Displays

Each client instance pushes a heartbeat to mb-5-mgmt on a schedule, without blocking its own work; mb-5-mgmt never polls instances. Its HTTP endpoints on each instance (see [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility|Mybizz Management Visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md) ADR) remain for control and on-demand checks. From the heartbeats it presents:

- Last active timestamp per client
- Background task health (last run, success/failure)
- Error count and last error per client
- Subscription and billing status, from Paddle
- Container memory use, from the provisioning runner's server report, with the 80% alert that triggers the container resize ([[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md))
- Database size from each heartbeat; AI and voice spend for the month, counted by Mybizz's AI and voice gateway
- Data transfer per container, from the provisioning runner's server report: a notice to the client and the developer at 150 GB and at 500 GB a month
- Each client's own Cloudflare storage: a notice to the client at 8 GB, before Cloudflare starts billing the client above 10 GB
- Each client domain's resolution, certificate validity and registration expiry, checked daily; the client is warned 30 days before expiry

### Watching the Watcher

mb-5-mgmt is itself the monitoring layer, so its own failure would go unnoticed. mb-5-mgmt publishes a status endpoint that reports a fault when mb-5-mgmt fails or when any active client's heartbeat is more than 30 minutes old; suspended and exited clients are excluded, as is a client whose heartbeat alert has been marked handled, until that alert closes and reopens. One UptimeRobot check calls the endpoint every 5 minutes and emails the developer on a fault. Client instances keep running while mb-5-mgmt is down.

---

## Alternatives Rejected

| Alternative | Reason rejected |
|---|---|
| Prometheus + Grafana | External infrastructure; contradicts hosted simplicity; overkill for 100-client scale |
| Anvil App Logs (per-app) | No consolidated view; IDE-bound; no alerting |
| Manual per-app IDE monitoring | Not scalable at 100 clients; reactive not proactive |
| Third-party SaaS monitoring (Datadog, New Relic) | External dependency; cost; no native Anvil integration |

---

## Consequences

- ✅ Consolidated monitoring across all 100 client instances in one dashboard
- ✅ No external infrastructure or third-party monitoring subscriptions required
- ✅ Monitoring logic ships with master_template — all client instances monitored automatically
- ✅ Each container's Docker logs, Ubicloud's database metrics, and Anvil's tools on App 1, remain available for deep diagnostics when needed
- ⚠️ `health_log`, `error_log` and `activity_log` are part of every application's schema and of App 3's table definitions
- ⚠️ Heartbeat background task adds to per-client scheduled task load — must be accounted for in each client container's memory

---

## Relationship to Platform Tools

The platforms' own observability tools are not replaced — they are complementary:

| Tool | Use case |
|---|---|
| mb-5-mgmt dashboard | Day-to-day operational monitoring across all clients |
| Docker container logs, through the runner | Deep diagnostic investigation of a specific client issue |
| Runner server reports and Ubicloud database metrics | Performance investigation of a specific client instance |
| UptimeRobot | The one external check: mb-5-mgmt's status endpoint, every 5 minutes |
| Anvil App Logs, Profiling and Tracing on App 1 | Code-level bottleneck analysis during development |

---

## Related Documents

| Document | Relationship |
|---|---|
| [[[default:adr-global/adr-payment-security-boundary-vault\|Payment Security Boundary Vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md) | Audit log pattern (existing) extended by this ADR |
| [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md) | HTTP endpoint mechanism by which management queries client metrics |

## Links

- **Governs:** [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md) (the audit log pattern).
- **Uses:** [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md) (heartbeats and endpoints); [[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md) (memory alerts); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (sending the heartbeat); [[[default:anvil-docs/editor/app-logs/_index]]](C:/dev/project-library-global/anvil-docs/editor/app-logs/_index.md) (Anvil's own logs); [[[default:specifications-global/spec-observability]]](C:/dev/project-library-global/specifications-global/spec-observability.md) (what is measured); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (the runner and database metrics).
- **Topics:** hosting; reports.
