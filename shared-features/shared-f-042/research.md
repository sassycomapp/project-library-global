---
title: "shared-f-042-research"
updated: "2026-12-28"
doc-id: "mb-4c839a35"
type: feature
tags: ["outside services", "payments"]
aliases: ["mb-4c839a35"]
---
# Mybizz Easyship Research

What Easyship's public documentation states about the points that [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md), decision 10, requires settled before any build, and what remains to be confirmed in an Easyship test account. Research date: 2026-12-14.

## 1. Points and findings

| Point | What the public documentation states | Source | Settled |
|---|---|---|---|
| Plans | Free, Plus, Premier, Enterprise (shown as Scale in the comparison). The Free plan is free; the page does not show the paid plans' monthly prices or currency | https://www.easyship.com/plans | No: prices to read in the test account |
| API on the Free plan | The Free plan includes no Advanced API calls; Plus, Premier and Enterprise include Advanced API endpoints, with overage charged only beyond each plan's included Advanced calls, at about 0.003 to 0.005 a call (currency not shown). No per-label or per-shipment API fee is stated; costs are "your subscription plan, plus the cost of postage and insurance" | https://www.easyship.com/plans | No: which endpoints are Advanced is not stated |
| Endpoints | Rates, shipments, labels and tracking endpoints exist; the reference names no plan per endpoint | https://developers.easyship.com/ | No: plan per endpoint to confirm |
| Own courier account | "Link Your Own Courier Account" is a Plus feature. The comparison has a row "Your Own Courier Account Labelling Fee" with no value shown | https://www.easyship.com/plans | No: the fee to read in the test account |
| Tracking webhooks | Yes. Events `shipment.tracking.statuschanged` and `shipment.tracking.checkpointscreated`; also `shipment.label.created`, `shipment.label.failed`, `shipment.cancelled`, `shipment.warehouse.stateupdated`. The sample payloads write the event type as `shipment.tracking.status.changed` and `shipment.tracking.checkpoints.created` | https://developers.easyship.com/reference/webhooks-guide.md | Yes; the event-type spelling is read from a real webhook |
| Webhook security | Header `X-EASYSHIP-SIGNATURE`: a JSON web token signed with HS256 using the webhook's secret key, which starts `webh_`. Failed deliveries retry 30 times at 1-minute intervals; the webhook is then switched off | https://developers.easyship.com/reference/webhooks-guide.md | Yes |
| Rate limit | 60 requests a minute and 10 a second; sandbox 6 a minute and 1 a second | https://developers.easyship.com/reference/rate-limit.md | Yes |

## 2. Design consequences

- Each client instance checks `X-EASYSHIP-SIGNATURE` with the client's webhook secret, held in the Vault with the API token, and rejects a webhook that fails the check.
- Easyship switches a webhook off after its last failed retry, so f-042's design states how a client instance detects that tracking updates have stopped.
- Checkout's live rate requests stay within 10 a second per client account.

## 3. To confirm in an Easyship test account

David opens a free Easyship account (no card) and reads, in its plan and billing pages and its API settings:

1. The paid plans' monthly prices and currency.
2. Whether the Free plan's API token can get rates, create a shipment, buy a label and read tracking, or which of these count as Advanced calls.
3. The own-courier labelling fee on the Plus plan.
4. The event-type spelling of one real tracking webhook, sent to a test address.

The results are added to section 1 before any build starts, Mybizz-CS included (Phase E of its run), as decision 10 requires.

## Links

- **Governs:** [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (decision 10).
- **Uses:** [[[default:shared-features/shared-f-042/scope]]](C:/dev/project-library-global/shared-features/shared-f-042/scope.md) (the rules these facts serve); [[[default:shared-features/shared-f-042/specification]]](C:/dev/project-library-global/shared-features/shared-f-042/specification.md) (the design that relies on them).
- **Topics:** outside services; payments.
