from ed import *
apply([
(PL('mb-3-cs')+'docs-standard-local/observability-requirements.md',"| A webhook that could not be applied | Notice on the Dashboard; the event stays unprocessed in `webhook_log` |",
 "| A webhook that could not be applied | The event stays in `webhook_log` with its error and is retried every 5 minutes; the error is counted in the heartbeat to Mgmt |"),
(G+'specifications-global/spec-api-specification.md',"Every 5 minutes, unprocessed `webhook_log` rows are retried","Every 5 minutes, unprocessed `webhook_log` rows (`status` `received` or `failed`) are retried"),
(G+'adr-global/adr-real-time-and-background-tasks.md',"| Webhook processing | Not retried automatically | — | — | Error kept on the `webhook_log` row and pushed to mb-5-mgmt; a failed dispatch is picked up by the 5-minute reconciliation task",
 "| Webhook processing | Retried by the 5-minute reconciliation task | — | 5 minutes | Error kept on the `webhook_log` row and counted in the heartbeat to mb-5-mgmt; the reconciliation task picks up every row not `processed`"),
])
