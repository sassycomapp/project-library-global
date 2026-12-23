from ed import *
s=lambda f:SF+f
apply([
(s('f-018/specification.md'),'or goes to another address (f-014) |','or goes to another address, except the sign-in code of `request_demo_code` (f-014) |'),
(s('f-014/specification.md'),'any other email is recorded and not sent','the sign-in code of 1.1 step 1 is also sent; any other email is recorded and not sent'),
(s('f-015/scope.md'),'(webchat, voice, WhatsUp)','(webchat, voice, WhatsApp)'),
(s('f-015/specification.md'),'(webchat, voice, WhatsUp)','(webchat, voice, WhatsApp)'),
(s('f-018/specification.md'),'adds the referral banner to `transactional` email to customers when','adds the referral banner to `marketing` email when'),
(s('f-017/specification.md'),'`accept_quote(token)` runs in one transaction: when','`accept_quote(token, acceptances)` runs in one transaction: it calls f-026 `record_acceptance`, and refuses with `acceptance_needed` when a policy is published and its box is not ticked; when'),
(s('f-017/specification.md'),'| `token` | Invoice payment link, or — | `not_found`,','| `token`; for `accept_quote`, the acceptances | Invoice payment link, or — | `acceptance_needed`, `not_found`,'),
(s('f-016/specification.md'),'`create_lead(contact, source, service_id, summary, urgency)`','`create_lead(contact, source, service_id, summary, urgency, capture_id, landing_page_id, source_detail)`, the last three empty unless a form gives them (f-020),'),
(s('f-023/specification.md'),"sent with each new utterance;","sent with each new utterance with every answer in its labelled form (1.4 step 3), leaving out any answer about a restricted person;"),
(s('f-021/specification.md'),'and a reply from the business sets `next_action_at` again.','and a reply from the business sets `next_action_at` to now plus `followup_delay_hours` (f-048 `send_reply` calls `start_followup(lead_id)`).'),
(s('f-021/specification.md'),'| `reset_followup` | f-048 | 1.1 step 4 |','| `reset_followup`, `start_followup` | f-048 | 1.1 step 4 |'),
(s('f-021/specification.md'),'| `run_followups`, `reset_followup` |','| `run_followups`, `reset_followup`, `start_followup` |'),
(s('f-048/specification.md'),"After a send it sets the open lead's `next_action_at` to now plus `followup_delay_hours` (f-021 specification 1.1 step 4) and,","After a send that is not a follow-up it calls f-021 `start_followup(lead_id)` for the contact's open lead and,"),
])
