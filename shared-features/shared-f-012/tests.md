---
title: "shared-f-012-tests"
updated: "2026-12-28"
doc-id: "mb-8280517c"
type: test
tags: ["testing", "hosting", "security"]
aliases: ["mb-8280517c"]
---
# shared-f-012 — Acceptance tests

Shared by every product that uses f-012. Rule numbers are those of `scope.md`; groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md).

| Test | Starting state | Action | Passes when | Rule | Group |
|---|---|---|---|---|---|
| f-012-AT-01 | Two instances | Call `health` on the first with the second's token | 401; `mgmt_call_refused` in the first's audit trail | 2 | SC |
| f-012-AT-02 | One address | Call the endpoint with a wrong token 11 times in a minute | The 11th is refused by the rate limit | 2 | SC |
| f-012-AT-03 | An instance | Call an action nobody registered | 404 | 3 | SC |
| f-012-AT-04 | An instance | Call `health` with the right token | 200 with the health; `mgmt_call` with `health` in the audit trail | 3 | IN |
| f-012-AT-05 | An active instance | Call `suspend`, then `unsuspend` | The team pages show the suspended state and the public pages follow `public`, then every page is normal; the container ran throughout; no row changed but `account_state` | 4 | BR |
| f-012-AT-06 | Mgmt unreachable | Open the Vault | The opening completes at once; the event waits in `mgmt_outbox` | 5 | IN |
| f-012-AT-07 | Three events waiting, Mgmt back | The next heartbeat | The events reach Mgmt in order; `mgmt_outbox` is empty | 5 | IN |
| f-012-AT-08 | An event 8 days in the outbox | The next heartbeat | The row is gone; `events_dropped` is 1 | 5 | IN |
| f-012-AT-09 | Mgmt holding the hash of the instance's event push token | The instance sends an event; another instance sends one with this instance's reference but its own token | Mgmt files the first under this instance; the second under the other instance | 6 | SC |
| f-012-AT-10 | A week of events and heartbeats | Search every payload | No credential, Vault value, password or customer personal data; team members' data only in `owners_changed` and Help messages | 7 | SC |
| f-012-AT-11 | An instance running | Wait 15 minutes, and across a local midnight | A heartbeat with every field of 1.5 arrives; the first after midnight also carries `usage` | 8 | IN |
| f-012-AT-12 | A server function failing at one place | Make it fail 5 times in 10 minutes, then 20 more times in 30 minutes | One `error_threshold` event in the hour | 10 | IN |
| f-012-AT-13 | A scheduled task | Make it fail | One `task_failed` event with the task's name | 10 | IN |
| f-012-AT-14 | Mgmt answering | Send a Help message | The request reaches Mgmt with the event push token and returns the reference within 10 seconds | 1, 9 | IN |
| f-012-AT-15 | Mgmt not answering | Ask for domain records in the setup wizard | After at most 10 seconds the step shows that Mybizz could not be reached; nothing is added to `mgmt_outbox` | 9 | IN |

## Links

- **Built from:** [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md); [[[default:shared-features/shared-f-012/specification]]](C:/dev/project-library-global/shared-features/shared-f-012/specification.md).
- **Topics:** testing; hosting; security.
