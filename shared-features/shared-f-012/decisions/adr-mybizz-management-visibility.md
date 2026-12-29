---
title: "adr-mybizz-management-visibility"
doc-id: "mb-1962f48d"
updated: "2026-12-28"
type: feature
tags: ["hosting", "security", "outside services"]
aliases: ["mb-1962f48d"]
---
# `mybizz-management-visibility` ADR — mb-5-mgmt Visibility and Control

**Status:** Confirmed  

---

## Context

mb-5-mgmt requires three capabilities with respect to client instances:

1. **Read** — health metrics, last active, error counts, billing status, background task health
2. **Write and Control** — push notifications, suspend accounts, trigger configuration changes
3. **Receive events** — payment failures (from Paddle, never from the client instance), background task errors, Vault access alerts, error thresholds

Every client instance is a separate Anvil App Server with its own database ([[[default:specifications-global/spec-client-instance-hosting|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md)). Anvil provides no native cross-app data access outside of the dependency model. mb-5-mgmt cannot depend on each client instance (inverse of the intended dependency direction), and client instances cannot depend on mb-5-mgmt (circular, and architecturally wrong).

---

## Decision

Communication between mb-5-mgmt and client instances is via **bidirectional HTTP endpoints**, secured with per-client Bearer tokens. Three communication patterns are implemented here; the fourth, instance requests, is in the scope, rule 1.

The client instances' containers and databases are created, released to and removed by mb-5-mgmt through each application server's provisioning runner (see Platform access below) ([[[default:specifications-global/spec-client-instance-hosting|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) sections 6 to 8). The application itself is reached only through the endpoints below.

---

## Communication Pattern 1 — mb-5-mgmt → Client Instance

**Used for:** On-demand data reads, control actions, push notifications

Master_template includes a `server_modules/management_endpoints.py` module that exposes secured HTTP endpoints. These ship with every client instance automatically.

```
POST /_/api/management/health             → returns health metrics, last active, error summary
POST /_/api/management/status             → returns the account state, the release and the feature switches
POST /_/api/management/suspend            → sets the account state to suspended
POST /_/api/management/unsuspend          → sets the account state to active
POST /_/api/management/push_notification  → writes a platform notification for the Owners, or one user
POST /_/api/management/set_platform_config → sets a setting that Mybizz sets for every instance
POST /_/api/management/plan_summary       → writes the plan, the next renewal preview and the referrals to the client's plan_summary table
```

**Authentication:** Each request must include a Bearer token in the `Authorization` header. The token is compared with the instance's `mgmt_bearer_token`, held in its settings file (f-002). Requests without a valid token are rejected with HTTP 401. Every action and its handling are in [[[default:shared-features/shared-f-012/specification]]](C:/dev/project-library-global/shared-features/shared-f-012/specification.md) section 1.1.

**Triggered by:** mb-5-mgmt UI (actions by Mybizz) and on-demand checks.

---

## Communication Pattern 2 — Client Instance → mb-5-mgmt

**Used for:** Event push (payment failures are not pushed: they reach mb-5-mgmt from Paddle) — background task errors, error threshold exceeded, Vault access

mb-5-mgmt exposes an event receiver HTTP endpoint:

```
POST /_/api/events/receive  → logs incoming client event to mb-5-mgmt event table
```

Master_template's server modules call this endpoint when key events occur. The call is non-blocking: each event is written to an outbox and sent in the background, and an unsent event is sent again with the next heartbeat ([[[default:shared-features/shared-f-012/specification]]](C:/dev/project-library-global/shared-features/shared-f-012/specification.md) section 1.2).

**Authentication:** Each client instance includes its own event push token, held as f-002 sets out ([[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) section 1.1). mb-5-mgmt keeps the token's SHA-256 hash, checks each call against it, and knows the instance by it.

**Events pushed:**
- Background task failure
- Unhandled exception (error threshold, [[[default:shared-features/shared-f-012/specification]]](C:/dev/project-library-global/shared-features/shared-f-012/specification.md) section 1.4)
- Vault access (every occurrence)

---

## Communication Pattern 3 — Heartbeat Push

**Used for:** Proactive health monitoring across all client instances

Each client instance runs a scheduled background task, every 15 minutes, that sends its health summary (the same content as `/management/health`) to mb-5-mgmt's event receiver, without blocking its own work. mb-5-mgmt never polls instances. It keeps only the latest heartbeat's figures, in the client's registry record and health record (`mb-5-mgmt` f-073), and a client whose heartbeat is more than 30 minutes old triggers an alert to Mybizz. The heartbeat carries the client's database size.

---

## Subscription Billing

mb-5-mgmt learns of every subscription payment from Paddle, not from the client instance. Paddle's notifications reach mb-5-mgmt's endpoint `/_/api/paddle`; what mb-5-mgmt does with each one, suspension and exit included, is in [[[default:shared-features/shared-f-013/specification]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md) sections 1.3 and 1.6.

---

## Operations Automation

Mybizz is run by one person who does not watch supplier consoles. Every recurring operation is carried out by mb-5-mgmt or by a scheduled job, and mb-5-mgmt tells the developer what happened.

### Platform access

mb-5-mgmt reaches the platform through these keys, held in its Vault ([[[default:security-global/cloud/sec-client-provisioning-security]]](C:/dev/project-library-global/security-global/cloud/sec-client-provisioning-security.md)):

| Key | Scope | Used by |
|---|---|---|
| Token of each application server's provisioning runner (Mgmt holds its hash) | That server's own jobs and report | **New client**, **Release**, both resize actions, **Suspend**, **Remove**, scheduled checks |
| Hetzner API key, one per project | Read and write in that project's own Hetzner project only | **Add server**, **Rebuild server** |
| Ubicloud API key | The database service | The database stages, **Rebuild** |

### Scheduled checks

| Check | Frequency | Action |
|---|---|---|
| Heartbeat age | Continuous | An active client whose heartbeat is more than 30 minutes old makes the status endpoint report a fault. Suspended and exited clients are excluded |
| Container memory | On each runner memory report above 80% | The container resize of [[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md) |
| Client count | Daily | The database stages of [[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md): 16 GiB at client 60 and 32 GiB at client 130. The staffing and insurance steps at clients 20 and 25 are [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-081/specification]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-081/specification.md)'s |
| Fair-use limits | Every 15 minutes; email counts arrive once a day | Each limit of [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) measured and enforced |
| Backup check | Daily | Each client's nightly copy checked for arrival, date and size |
| Restore drill | Monthly | One client's nightly copy restored by a scratch instance on its own server into a scratch database and compared (`mb-5-mgmt` f-073) |
| Domain and certificate check | Daily | Each client domain checked for resolution, certificate validity and registration expiry; the client is warned 30 days before expiry |
| Image findings | On each scan report | The 14-day countdown on each high or critical finding, with messages on days 7 and 10 ([[[default:adr-global/adr-dependency-update-model\|Dependency Update Model]]](C:/dev/project-library-global/adr-global/adr-dependency-update-model.md)) |
| Access key expiry | Daily | Rotation instructions sent 14 days before each Hetzner, Ubicloud, Paddle or Groq API key, or the Polly keys, is due for replacement |
| Company operations | Daily | Company deadlines, the bank feed, certificate and insurance dates: [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-081/specification]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-081/specification.md) |

### Actions

- **New client**, **Release** and **Remove**, as [[[default:specifications-global/spec-client-instance-hosting|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) sections 6 to 8 set out. **Release** stages every release: test client instance, 10% of clients, all clients, with a health check and automatic rollback at each stage, and releases only an image whose signature verifies.
- **Suspend**: closes one client's instance to the public and records the reason, stopping the container when the instance does not answer, for an abuse report or a breach of the acceptable-use terms ([[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md)). The payment suspension uses the same `/management/suspend` channel.
- **Rebuild server** replaces a failed application server and recreates its clients' containers; **Rebuild** restores every client into a new database service ([[[default:specifications-global/spec-deployment|Deployment Specification]]](C:/dev/project-library-global/specifications-global/spec-deployment.md)).

### Status endpoint

mb-5-mgmt publishes a status endpoint that reports a fault when mb-5-mgmt itself fails or when any heartbeat check fails whose alert has not been marked handled. UptimeRobot checks it every 5 minutes and emails the developer, so a stopped mb-5-mgmt is noticed even though it is the system that does the noticing ([[[default:adr-global/adr-observability-architecture|Observability Architecture]]](C:/dev/project-library-global/adr-global/adr-observability-architecture.md)).

### Audit record, incidents and messages

Mgmt writes its audit record, records each security incident with its timeline and tells the developer by a daily summary and immediate messages: [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-080/specification]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-080/specification.md).

---

## Security Model

| Direction | Token type | Stored in |
|---|---|---|
| Mybizz → Client | Per-client Bearer token (unique per instance) | Mgmt's Vault; the client's settings file (f-002) |
| Client → Mybizz | Per-client event push token (unique per instance) | Its SHA-256 hash in Mgmt; the token in the client's settings file (f-002) |

Per-client tokens ensure that compromise of one client instance does not affect any other. Token generation is part of the client activation process (see [[[default:specifications-global/spec-client-activation-runbook|Client Instance Activation Runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md)).

---

## Client Registry

The client registry, its fields and its amendment log are [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-070/mb-5-mgmt-f-070-schema]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-070/mb-5-mgmt-f-070-schema.md). The registry holds no credential: the management bearer token is in Mgmt's Vault (`mb-5-mgmt-f-002-a`), the event push token only as its SHA-256 hash.

mb-5-mgmt also keeps a `referrals` table, one row per referral: `referrer_id` and `client_id` (the referring and the referred client), `state` (`pending`, `confirmed`, `used` or `void`), `first_transaction_id`, `used_transaction_id`, `created_at` and `updated_at`. The states and the rules for credits are in [[[default:shared-features/shared-f-013/specification|Client Billing]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md) section 1.5.

---

## Alternatives Rejected

| Alternative | Reason rejected |
|---|---|
| Shared hub app | Single point of failure across all clients; all clients depend on hub availability |
| Anvil Uplink, between apps or from a server | It does not join one Anvil app to another, and a Server Uplink key, needed for Mgmt to call a server, gives its holder the whole of Mgmt |
| Dependency model (reverse) | mb-5-mgmt depending on client instances is architecturally inverted |
| IDE log monitoring | Per-app only; not scalable; no alerting; each app must be signed into separately |

---

## Implementation Timing

`mb-5-mgmt` is built before launch, with master_template: it provisions every client instance, so no client is onboarded without it. The management endpoint module ships in master_template from the first release, so every client instance has the endpoints from day one.

---

## Consequences

- ✅ Full read, write, and control capability across all client instances from mb-5-mgmt
- ✅ Event-driven visibility without polling latency for critical events
- ✅ Per-client token isolation — security boundary between client instances
- ✅ Management endpoints ship automatically with every client instance via master_template
- ⚠️ mb-5-mgmt must store and manage per-client auth tokens securely
- ⚠️ HTTP endpoint base URLs must be captured at provisioning and stored in client registry
- ⚠️ Management endpoint module adds surface area to master_template — must be secured rigorously
- ⚠️ Event push calls from client instances to mb-5-mgmt assume mb-5-mgmt is running — failure handling must be non-blocking

---

## Additions to Client Activation Runbook

The following steps are added to the provisioning process:

- Generate unique management Bearer token for the new client instance
- Store token in Mgmt's Vault (`mb-5-mgmt-f-002-a`)
- Store token in the client's settings file (f-002)
- Record client instance base URL in mb-5-mgmt client registry
- Verify management endpoint responds correctly before completing activation

---

## Related Documents

| Document | Relationship |
|---|---|
| [[[default:adr-global/adr-observability-architecture\|Observability Architecture]]](C:/dev/project-library-global/adr-global/adr-observability-architecture.md) | Defines what metrics are written and queried |
| [[[default:adr-global/adr-client-instance-architecture\|Client Instance Architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md) | Confirms server modules (including management endpoints) live in master_template |
| [[[default:specifications-global/spec-client-activation-runbook\|Client Instance Activation Runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md) | Token generation and registry steps |
| [[[default:shared-features/shared-f-013/specification\|Client Billing]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md) | Paddle's notifications, suspension and exit for non-payment |

## Links

- **Governs:** [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (every instance is its own App Server and database).
- **Uses:** [[[default:shared-features/shared-f-012/specification]]](C:/dev/project-library-global/shared-features/shared-f-012/specification.md) (how each channel works); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/quickstart.md) (the endpoints both sides serve); [[[default:anvil-docs/external-resources/http-apis/creating-http-endpoints/authentication]]](C:/dev/project-library-global/anvil-docs/external-resources/http-apis/creating-http-endpoints/authentication.md) (per-client bearer tokens).
- **Topics:** hosting; security; outside services.
