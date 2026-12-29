---
title: "shared-f-012-scope"
updated: "2026-12-28"
doc-id: "mb-0705f7a7"
type: feature
tags: ["hosting", "security", "outside services"]
aliases: ["mb-0705f7a7"]
---
# shared-f-012 — Scope

## Purpose

Mybizz looks after every client instance from one place, Mgmt, without signing in to any instance and without any client data crossing between instances. Each instance answers Mgmt's calls, tells Mgmt what happens, and reports its health, so a fault is seen before the client notices it.

## Parts

f-012 has no parts.

## Rules

1. Every instance carries four channels to Mgmt, built on [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md): the management endpoint (Mgmt calls the instance); the event push and the heartbeat (the instance tells Mgmt, without waiting); and instance requests (the instance calls Mgmt and waits for the answer, only for the actions Mgmt registers: f-003's domain records, f-007's Help, f-013's plan change and Paddle portal link, f-046's WhatsApp connection and disconnection, and the AI and voice calls of Mybizz's gateway (`mb-5-mgmt` f-079)). There is no other channel between Mgmt and an instance.
2. **Management endpoint.** Mgmt calls the instance only at `/_/api/management/{action}`, with the instance's own management bearer token. A call with no token or a wrong token is refused and recorded; the endpoint is rate limited (f-009). It carries no credential: platform credentials reach the instance only through its settings file (decision 25).
3. Each feature that Mgmt must reach registers its own actions with the endpoint; the endpoint itself provides `health`, `status`, `suspend` and `unsuspend`. Every call and its result are written to the audit trail (f-001) with the action name only.
4. **Suspension.** `suspend` sets the instance's account state to suspended, which f-013 shows as its specification 1.6 and 1.8 set out; `unsuspend` clears it. The container keeps running and no data is changed.
5. **Event push.** Each feature pushes its events to Mgmt through one function. The push never makes the user or the task wait: every event is written to an outbox first and sent in the background, and an event that cannot be sent is sent again with the next heartbeat, in order, until Mgmt accepts it. Events older than 7 days are dropped and counted in the heartbeat.
6. Every event, heartbeat and instance request is authenticated by the instance's own event push token, by which Mgmt knows the instance. Mgmt keeps only its SHA-256 hash, because Mgmt only checks it; Mgmt keeps the management bearer token itself, because Mgmt sends it (`mb-5-mgmt-f-002-a`).
7. No call, event, heartbeat or request carries a credential, a Vault value, a password, or personal data of a customer, with one exception: the content of a gateway request, which Mgmt passes to Groq or Amazon Polly and never stores or logs (`mb-5-mgmt` f-079 rule 3). A team member's personal data reaches Mgmt only where a feature names it: the Owners' emails (f-001) and the sender of a Help message (f-007). Mgmt is the controller of its records of its clients' contacts.
8. **Heartbeat.** Every 15 minutes the instance sends its health; once per local day the heartbeat also carries the usage figures that features register. Mgmt never polls an instance.
9. **Instance requests.** A request waits at most 10 seconds, or 30 for a gateway request. When Mgmt cannot be reached or does not answer in time, the request fails with `mgmt_unavailable` and the feature that made it decides what the user sees (f-003 offers to try again; f-007 keeps the message in its own outbox). A request is never queued in `mgmt_outbox`.
10. **Error threshold.** A background task failure, and an unhandled error repeated 5 times within 15 minutes at the same place, are each pushed as one event; the same error is pushed again at most once an hour.

## Limits

- Everything Mgmt does with what it receives (the client registry, alerts, scheduled checks, actions) belongs to Mgmt's own features (`mb-5-mgmt` f-070 to f-081).
- The provisioning runner, which reaches containers and databases, is f-011's.
- Subscription billing reaches Mgmt from Paddle, never from the instance (f-013).

## Depends on

- f-001: the audit trail and the Owners' emails.
- f-002: the two tokens, held as platform credentials.
- f-004: the account state, held as a Mgmt-only `config` key.
- f-009: rate limiting and the rule on what is never logged.

## Links

- **Governs:** [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md) (the channels this feature carries); [[[default:security-global/cloud/sec-management-service-authentication]]](C:/dev/project-library-global/security-global/cloud/sec-management-service-authentication.md) (the two tokens).
- **Uses:** [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (the audit trail and Owners' emails); [[[default:shared-features/shared-f-002/scope]]](C:/dev/project-library-global/shared-features/shared-f-002/scope.md) (the two tokens as platform credentials); [[[default:shared-features/shared-f-004/scope]]](C:/dev/project-library-global/shared-features/shared-f-004/scope.md) (the account state config key); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md) (rate limiting and what is never logged); [[[default:shared-features/shared-f-003/scope]]](C:/dev/project-library-global/shared-features/shared-f-003/scope.md) (domain record requests); [[[default:shared-features/shared-f-007/scope]]](C:/dev/project-library-global/shared-features/shared-f-007/scope.md) (Help requests and messages); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md) (plan changes, portal link and suspension); [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md) (WhatsApp connection requests); [[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-012/tests]]](C:/dev/project-library-global/shared-features/shared-f-012/tests.md).
- **Topics:** hosting; security; outside services.
