---
title: "adr-real-time-and-background-tasks"
doc-id: "mb-1684942d"
updated: "2026-12-28"
type: decision
tags: ["hosting", "screens"]
aliases: ["mb-1684942d"]
---
# `real-time-and-background-tasks` ADR — Real-Time Updates and Background Task Architecture

**Status:** Approved  

---

## Context

The platform requires two forms of asynchronous behavior:

1. **Real-time updates** — Users expect to see new bookings, payment confirmations, and notifications without manual page refresh
2. **Background processing** — Campaign enrollment, appointment reminders, health monitoring, and webhook processing must happen without blocking the user

Anvil has no native WebSocket push from server to client. With 100 client instances each running multiple background tasks, the architecture must be designed for Anvil's actual capabilities.

---

## Decision

### Real-Time Updates: Client-Side Timer Polling

The platform uses client-side timer polling for near-real-time updates. A timer on key dashboard and list forms periodically calls a server function to check for new data.

**Pattern:**

```python
# In DashboardForm: `poll_timer` is a Timer component on the form
import anvil.server

class DashboardForm(DashboardFormTemplate):
    def __init__(self, **properties):
        self.init_components(**properties)
        self.last_check = None

    def form_show(self, **event_args):
        self.poll_timer.interval = 30

    def form_hide(self, **event_args):
        self.poll_timer.interval = 0  # stops the Timer

    def poll_timer_tick(self, **event_args):
        result = anvil.server.call('get_dashboard_updates', self.last_check)
        if result['has_updates']:
            self.update_display(result['data'])
            self.last_check = result['timestamp']
```

**Polling intervals by context:**

| Context | Interval | Rationale |
|---------|----------|-----------|
| Dashboard | 30 seconds | Balance between freshness and server load |
| Booking calendar (open) | 60 seconds | f-031 specification 1.11 |
| Background forms | 60 seconds | Lower priority; reduce server load |

**Why polling over alternatives:**

| Alternative | Reason not chosen |
|---|---|
| WebSocket push | Not available in Anvil |
| Streaming responses | Limited Anvil support; complex to implement |
| Server-sent events | Not natively supported in Anvil |

### Background Task Architecture

All asynchronous operations use Anvil's `@anvil.server.background_task` decorator. Every client instance runs on its own Anvil App Server, in its own container, where background tasks have no timeout limit ([[[default:specifications-global/spec-client-instance-hosting|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md)).

**Task inventory per client instance:**

| Task | Schedule | Purpose | Estimated Load |
|------|----------|---------|----------------|
| Health heartbeat | Every 15 minutes | Write health metrics to `health_log` table | Low |
| Campaign enrollment | Every 15 minutes | Process active campaign enrollments, send next email | Medium |
| Appointment reminders (24h) | Every 15 minutes | Send reminders for appointments in next 24 hours | Medium |
| Appointment reminders (1h) | Every 15 minutes | Send reminders for appointments in next 1 hour | Medium |
| Lifecycle stage updates | Hourly; acts once per local date, at local 02:00 or later | Recalculate contact lifecycle stages | Low |
| Follow-up, task reminders and automation rules | Hourly and every 15 minutes | f-021 specification sections 1.1, 1.2 and 1.4 | Low |
| Webhook processing | On event | Defer webhook payload processing from HTTP handler | Burst |

**Total per client instance:** ~6 scheduled tasks + event-driven webhook processing

**Load:** each client instance runs in its own container, so the scheduled-task load is counted per client container, not added up across clients.

### Per-Task Failure and Retry Policy

Each background task must define its failure behavior. The following table specifies the retry policy and failure action for each task:

| Task | On Failure | Max Retries | Retry Interval | Failure Action |
|------|-----------|-------------|----------------|----------------|
| Health heartbeat | Log failure, continue | 1 | Next scheduled run (15 min) | Mark instance `"degraded"` in `health_log` after 3 consecutive failures |
| Campaign enrollment | Skip failed contact, continue | 3 | 5 minutes (exponential backoff) | Log to `error_log`, skip contact, continue with next |
| Appointment reminders (24h) | Retry, then skip | 3 | 10 minutes | Log to `error_log`, send on the next run if missed |
| Appointment reminders (1h) | Retry, then skip | 2 | 5 minutes | Log to `error_log` — shorter window means fewer retries |
| Lifecycle stage updates | Retry full batch | 2 | 30 minutes | Log to `error_log`, run at the next hourly run |
| Automated task generation | Retry full batch | 2 | 30 minutes | Log to `error_log`, run on the next run (f-021) |
| Webhook processing | Retried by the 5-minute reconciliation task | — | 5 minutes | Error kept on the `webhook_log` row and counted in the heartbeat to mb-5-mgmt; the reconciliation task picks up every row not `processed` ([[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) section 2.4) |

**General rules:**
- All retries use exponential backoff unless specified otherwise
- Maximum retry window: 1 hour for hourly tasks, 24 hours for daily tasks
- After max retries exhausted: log to `error_log`, mark task as `"failed"` in the relevant table
- Critical task failures (webhook processing) trigger an alert to mb-5-mgmt
- Non-critical failures (campaign enrollment) are logged but do not trigger alerts

### Staggering

Health heartbeat and campaign enrollment tasks should be scheduled at different minute offsets per client to avoid thundering herd. Example: client A heartbeat at :00, client B at :01, client C at :02, etc.

### Webhook Processing Pattern

Webhook handlers (Stripe, Amazon SES through SNS) return HTTP 200 immediately, or the gateway times out and retries. Processing is deferred to a background task, as [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md) sets out.

---

## Consequences

- ✅ Near-real-time updates without WebSocket infrastructure
- ✅ All async operations use Anvil's native background task system
- ✅ Webhook handlers return 200 immediately — no gateway timeouts
- ⚠️ Polling adds server load — must be balanced against freshness needs
- ⚠️ Each client container's memory (1 GiB) is the ceiling for concurrent background tasks — measured on the test client instance under realistic load
- ⚠️ Client-side timers stop when the form is hidden — updates pause in background tabs
- ⚠️ The browser learns of critical events only by polling; Anvil has no server push to the browser

---

## Related Documents

| Document | Relationship |
|---|---|
| [[[default:adr-global/adr-observability-architecture\|Observability Architecture]]](C:/dev/project-library-global/adr-global/adr-observability-architecture.md) | Health heartbeat task feeds observability metrics |
| [[[default:adr-global/adr-anvil-platform-constraints\|Anvil Platform Constraints and Design Boundaries]]](C:/dev/project-library-global/adr-global/adr-anvil-platform-constraints.md) | Background task limits and server call latency constraints |
| adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency | Detailed webhook handling pattern |

## Links

- **Governs:** [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md) (webhook handling); [[[default:adr-global/adr-anvil-platform-constraints]]](C:/dev/project-library-global/adr-global/adr-anvil-platform-constraints.md) (no server push); [[[default:adr-global/adr-observability-architecture]]](C:/dev/project-library-global/adr-global/adr-observability-architecture.md) (what the heartbeat feeds).
- **Uses:** [[[default:anvil-docs/server/background-tasks/defining-and-running]]](C:/dev/project-library-global/anvil-docs/server/background-tasks/defining-and-running.md) (background tasks); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (scheduling them); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (webhook handlers); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (no task time limit on the App Server); [[[default:specifications-global/spec-api-specification]]](C:/dev/project-library-global/specifications-global/spec-api-specification.md) (webhook reconciliation).
- **Topics:** hosting; screens.
