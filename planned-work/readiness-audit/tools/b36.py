from ed import *
S=PL('mb-3-cs')+'docs-standard-local/'
E=[
(S+'integration-architecture.md',"- If R2 is unavailable, the write is queued and retried (Background Tasks); the Owner is told if it keeps failing.",
 "- If R2 is unavailable, a failed step of the nightly storage run is tried again the next hour and shows on the Dashboard's errors card (f-008 specification 1.2)."),
(S+'integration-architecture.md',"| Integration retry queue | `server_shared/retry_queue` | Every 15 minutes | Retry queued SES and R2 calls; notify the Owner after repeated failure |\n",""),
(S+'software-requirements-specification.md',"outside-service calls that fail are queued in `server_shared/retry_queue` and retried every 15 minutes; the Owner is notified after repeated failure.",
 "a failed connection to an outside service is retried at most 3 times, then fails with a clear message (`spec-integration`); unsent campaign email goes on a later run; a failed storage step is tried again the next hour; unprocessed webhook events are retried every 5 minutes."),
(S+'scaffold-spec.md',"export_service, retry_queue, demo_service","export_service, demo_service"),
(S+'deployment-procedures.md',"outgoing email is queued in each instance's retry queue and sent when sending returns;",
 "an email sent meanwhile is recorded as failed (`email_log`), and the calling feature shows its own fallback (f-018 specification);"),
(S+'observability-requirements.md',"background task status (last run, success or failure per task), queued retries |","background task status (last run, success or failure per task) |"),
(S+'observability-requirements.md',"| An integration call (Amazon SES, R2) still failing after its retries | Email to the Owner and a notice on the Dashboard |",
 "| A failed nightly storage step, or a failing channel | The Dashboard's errors card (f-005); a failed storage step also raises a `backup_failed` item (f-049) |"),
(G+'docs-platform/authoritative-schema.md',"background task status, queued retries, error count","background task status, error count"),
]
apply(E)
