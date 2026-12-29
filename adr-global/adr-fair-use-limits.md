---
title: "adr-fair-use-limits"
doc-id: "mb-f903b927"
updated: "2026-12-28"
type: decision
tags: ["hosting", "outside services", "business"]
aliases: ["mb-f903b927"]
---
# Fair-Use Limits

Status: Accepted

---

## Context

Every Mybizz client instance shares resources with other client instances: one Ubicloud database service, the application server it runs on, one Amazon SES account, one Groq organisation and one Hetzner account. One client's heavy or abusive use of a shared resource can slow, stop or cost money for every other client. Each client pays one flat monthly price, so a client's use carries no extra charge that would discourage excess.

Mybizz is run by one person who does not watch supplier consoles. Every limit must therefore be measured and enforced automatically, and must stop excess before it harms other clients, while staying well above normal and heavy use.

---

## Decision

1. **Every shared resource carries a limit per client.** Each limit is set well above the budgeted use of a team of about six using every feature every working day, so normal and heavy use never reaches it.

2. **The limits are these:**

| Resource | Budgeted use | Warning to the client | Hard limit | At the hard limit |
|---|---|---|---|---|
| Database connections | Up to 3; 10 for an Enterprise client | None | 3; 10 for Enterprise | Further requests wait for a free connection. |
| Database query time | Under 1 second | None | 60 seconds per query | The query is cancelled and logged. |
| Idle open transaction | None | None | 120 seconds | The database session is ended. |
| Database size | 100 MB a year | 1 GiB | 2 GiB; the Mgmt Owner may set a client a larger allowance, with the warning at half of it | Bulk imports are switched off for that client, and David is notified. |
| Website images | About 200; about 600 for a shop | 80% of the limit | 500 images; 1,000 on Mybizz-Ecom; 3,000 on Enterprise | Uploads are refused until images are deleted or the client takes Enterprise; nothing stored is removed (f-029). |
| Container memory | 1 GiB; 8 GiB, fixed, for an Enterprise client ([[[default:adr-global/adr-tiers-model\|Tiers Model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md), Enterprise) | None; Mgmt raises the container at 80% use (`mb-5-mgmt` f-074) | 2 GiB container; 8 GiB for Enterprise | No further raise; David is notified. |
| Marketing email | About 10,000 a month | 20,000 | 25,000 a month | Marketing sends pause until the next month. Booking, invoice and sign-in emails continue. |
| All email | About 12,000 a month | 40,000 | 50,000 a month | All sending except sign-in email pauses until the next month; David is notified. |
| Email reputation | Bounces under 2%, complaints under 0.05% | SES warns at its reputation policy's warning level | SES reputation policy pause level | SES pauses that client's sending alone. Mgmt notifies the client and David. |
| AI and natural voice spend | £5.60 a month | £5.60 | £16.80 a month | AI and the Amazon Polly voice pause until the next month. Spoken answers continue in the device's own voice, in the same language. |
| AI request rate | A few a minute | None | 20 a minute | Further requests wait. |
| Data transfer | Within 150 GB | 150 GB | 500 GB a month | The client and David are notified and a way forward is agreed; without one, the client may be suspended 14 days after written notice (`mb-5-mgmt` f-075). |
| Client's own Cloudflare storage | Under 10 GB | 8 GB | None | Cloudflare bills the client directly above 10 GB. |

3. **The database limits are set on each client's database user** when the user is created: a connection limit of 3, a statement timeout of 60 seconds and an idle-in-transaction timeout of 120 seconds. PostgreSQL enforces them itself, so they hold even when Mgmt is down.

4. **Mgmt measures every other limit.**
   - Database size arrives with each client container's heartbeat.
   - Website images are counted by the instance itself at each upload (f-029).
   - Container memory comes from the provisioning runner's server report.
   - Email volumes come from each instance's daily usage figures (f-018); email reputation is enforced by the SES tenant reputation policy itself and read by Mgmt from SES.
   - AI and voice spend is counted per request by Mgmt's AI and voice gateway (`mb-5-mgmt` f-079), which also holds the request rate.
   - Data transfer comes from the provisioning runner's server report for the client's container.
   - Mgmt checks the figures every 15 minutes (`mb-5-mgmt` f-075).

5. **The Groq organisation carries its own spend limit of £1,700 a month,** with alerts at 50%, 75% and 90%. It covers every client at its AI and voice cap at 100 clients, so no single client can exhaust the shared limit while every client stays within its own.

6. **Notifications.** At a warning, Mgmt emails the client's owner with the figure and the limit. At a hard limit, Mgmt emails the client's owner and sends David an immediate message. Every warning and every hard-limit action is written to Mgmt's audit record and listed in David's daily summary.

7. **The limits are contractual.** The client service agreement carries every limit of point 2 as fair-use terms, together with the acceptable-use terms.

8. **Acceptable use and abuse reports.** A client's website or email used for spam, phishing or unlawful content breaches the acceptable-use terms. Every client website footer shows `abuse@mybizz.live`, which forwards to David. On a confirmed report, David uses Mgmt's **Suspend** action, which closes that client's instance alone to the public and records the reason ([[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-071/specification]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-071/specification.md) section 1.3).

---

## Rationale

1. A limit per client turns a shared resource into a fair share. One client can never take the capacity, the reputation or the budget that every other client depends on.
2. Limits far above budgeted use mean no ordinary client ever meets one, so the limits cost nothing in client goodwill.
3. Database limits held by PostgreSQL itself do not depend on Mybizz's code or on Mgmt being up.
4. SES's per-tenant reputation policy pauses one client's sending before Amazon reviews the whole account, so one client's bad list cannot stop every client's email.
5. The Groq organisation limit is a second line behind the per-client cap: a fault in per-client metering can cost at most a known amount.
6. Fair-use terms in the agreement make every limit enforceable without dispute.
7. A published abuse address and a one-client **Suspend** action let Mybizz act before Hetzner, Ubicloud or Amazon acts against the whole account.

---

## Consequences

- The highest cost of one client, with every limit reached, is £42.40 a month, which each client's £119 covers: two places on an application server £11.66, email £3.75, AI and voice £16.80, Paddle's fee £6.32 and a share of the database service at 30 clients £3.87; data transfer stays within each server's included allowance (the Mybizz budget, `mybizz-live-budget.xlsx` in `data-mybizz-mgt\business\mybizz-live`).
- Client provisioning creates each database user with the limits of point 3 ([[[default:specifications-global/spec-client-activation-runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md)).
- Mgmt carries the measurements, notifications and the **Suspend** action ([[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md)).
- Mgmt's AI and voice gateway counts AI and voice spend and holds the request rate.
- The test suite tests every limit against simulated suppliers ([[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md)).

---

## Related Documents

- [[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md)
- [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md)
- [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md)
- [[[default:specifications-global/spec-integration]]](C:/dev/project-library-global/specifications-global/spec-integration.md)
- The client service agreement of each business

## Links

- **Governs:** [[[default:adr-global/adr-tiers-model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md) (Enterprise allowances).
- **Uses:** [[[default:shared-features/shared-f-029/scope]]](C:/dev/project-library-global/shared-features/shared-f-029/scope.md) (website image limit); [[[default:shared-features/shared-f-018/specification]]](C:/dev/project-library-global/shared-features/shared-f-018/specification.md) (email volumes); [[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md) (container memory raising); [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md) (measurements and Suspend); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (where limits are enforced); [[[default:specifications-global/spec-client-activation-runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md) (database limits at provisioning); [[[default:specifications-global/spec-integration]]](C:/dev/project-library-global/specifications-global/spec-integration.md) (supplier services).
- **Tested by:** [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) (limit tests).
- **Topics:** hosting; outside services; business.
