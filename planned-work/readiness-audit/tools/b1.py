from ed import *
FD=PL('mb-1-fda')+'docs-local/mb-1-fda-'
BZ='/mnt/c/data-mybizz-mgt/business/mybizz-fda/mb-1-fda-feature-list.md'
E=[
(SF+'f-002/schema.md','| `stripe_webhook_secret_test` | Test webhook signing secret | `instance` | f-032 |\n','''| `stripe_webhook_secret_test` | Test webhook signing secret | `instance` | f-032 |
| `openrouter_api_key` | The client's own OpenRouter key | `owner` | f-022.2 |
| `google_calendar_refresh_token_{user id}` | A team member's Google Calendar refresh token, one entry per connected team member | `instance` | f-031.2 |
| `easyship_api_token` | The client's Easyship API token | `owner` | f-042 |
| `easyship_webhook_secret` | The client's Easyship webhook secret | `owner` | f-042 |
| `whatsapp_token` | The client's WhatsApp business token | `instance` | f-046 |
| `smsgate_username` | SMSGate username | `owner` | f-047 |
| `smsgate_password` | SMSGate password | `owner` | f-047 |
| `smsgate_signing_key` | SMSGate webhook signing key | `owner` | f-047 |
| `smsgate_passphrase` | SMSGate encryption passphrase | `owner` | f-047 |
'''),
(SF+'f-009/specification.md','with `ip:{address}` (10 a minute) (spec-security section 3).','with `ip:{address}` (10 a minute) (spec-security section 3), except an endpoint whose feature sets a limit of its own, and an endpoint that has already checked its caller\'s token or signature.'),
(G+'specifications-global/spec-security.md','| Rate limit — unauthenticated | 10 requests/minute/IP |','| Rate limit — unauthenticated | 10 requests/minute/IP, except an endpoint whose feature sets a limit of its own, and an endpoint that has already checked its caller\'s token or signature (f-009) |'),
(SF+'f-044/specification.md','and stops while the window is closed.','and stops while the window is closed. Its own limit is `check_rate("chat-poll:" + session id, 30, 1 minute)` (f-009).'),
(SF+'f-044/scope.md','the same checks as the enquiry form (f-020), limits per hashed network address and per conversation,','limits per hashed network address and per conversation,'),
(SF+'f-044/tests.md','| f-044-AT-09 | Approval mode `autonomous_low_risk`; a booking-confirmation question | Ask | The reply shows within seconds | 5 | LG |','| f-044-AT-09 | Approval mode `autonomous_low_risk`; an approved acknowledgement reply for webchat | Ask a first question | The acknowledgement shows within seconds; the AI\'s answer waits for approval | 5 | LG |'),
(SF+'f-048/specification.md',"a refused send stays `approved` with the reason.","a refused send stays `approved` with the reason. After a send it sets the open lead's `next_action_at` to now plus `followup_delay_hours` (f-021 specification 1.1 step 4) and, in Mybizz-FDA, moves a lead at `new_enquiry` to `responded` with `move_lead_stage` (`mb-1-fda-f-016-a` rule 2)."),
(SF+'f-048/specification.md','Before sending it checks `do_not_contact`,','Before sending it checks `do_not_contact` (an approved webchat reply is still shown in the chat, f-044 specification 1.2 step 4),'),
(SF+'f-048/specification.md',"email by f-018 in the enquiry's thread","email by f-018 `send_email` with `kind` `transactional` and `related_id` the message, in the enquiry's thread"),
(SF+'f-048/specification.md','   - the knowledge pack `knowledge_for(text, "public")` (f-043);\n','   - the knowledge pack `knowledge_for(text, "public")` (f-043);\n   - the client\'s lead rules (`business_profile.lead_rules`, f-004), where the client has set them: which enquiries are qualified, which are urgent and which are politely declined;\n'),
(SF+'f-048/specification.md','Server-only: `receive_inbound`, `draft_enquiry`, `draft_followup`, `send_reply`.','Server-only: `receive_inbound`, `draft_enquiry`, `draft_followup`, `send_reply`. f-048 registers the check of the setup step `lead_rules` (f-003 `register_step`): the rules are saved.'),
(SF+'f-048/specification.md','the name the message gives and `source` the channel;','the name the message gives and `source` the channel (`enquiry` for `webform`);'),
(SF+'f-048/specification.md','| `list_inbox` | Team members | Filters','| `list_inbox` | Owner, Manager, Admin; Staff for the contacts of f-016 rule 7 and for enquiries assigned to them or to no one | Filters'),
(SF+'f-048/specification.md','| `get_thread` | Team members | Contact or thread | Messages | — |','| `get_thread` | As `list_inbox` | Contact or thread | Messages | `not_allowed` |'),
(SF+'f-048/schema.md','the email as received or sent (f-018, forwarding mode)','the email as received (f-018)'),
(SF+'f-048/schema.md','`voice` (f-045) |','`voice` (f-045); `reply_kind`: `acknowledgement` / `answer` / `booking_confirmation` / `booking_reminder` (f-048, f-031) |'),
(SF+'f-016/schema.md','| `urgency` | string | `normal` / `high` |','| `urgency` | string | `normal` / `urgent` |'),
(SF+'f-004/specification.md','f-020.1, f-044, f-046, f-047 | Owner |','f-020.1, f-046, f-047 | Owner |'),
(SF+'f-004/specification.md','| `approval` | Approval and follow-up | f-049, f-021.1 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |\n','| `webchat` | Webchat | f-044 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |\n| `approval` | Approval and follow-up | f-049, f-021.1, f-048 | Owner, Manager | ✔ | ✔ | ✔ | ✔ |\n'),
(SF+'f-043/specification.md','3. Settings → Knowledge shows the pack','3. Knowledge → Preview (Owner, Manager) shows the pack'),
(SF+'f-043/specification.md','with `approved_by` and `approved_at`','with `approved_by_id` and `approved_at`'),
(SF+'f-049/specification.md','with `closed_by` empty','with `closed_by_id` empty'),
(SF+'f-043/scope.md','8. The Owner and Managers approve, edit and archive;','8. The Owner and Managers approve, edit and archive, except that any team member who approved a reply saves it as an approved FAQ (rule 5);'),
(SF+'f-043/scope.md','f-015 sample data; f-019 roles;','f-001 roles; f-015 sample data;'),
(SF+'f-043/tests.md','| f-043-AT-18 | 500 FAQs | Save one more | `limit_reached` | 8 | BR |','| f-043-AT-18 | 500 FAQs | Save one more | `limit_reached` | Limits | BR |'),
(SF+'f-047/scope.md','f-021 tasks;','f-021 follow-ups;'),
(SF+'f-031/scope.md','no SMS reminders,','no SMS reminders except for a booking from a front desk conversation by SMS (specification 1.7),'),
(SF+'f-018/specification.md','and, in Mybizz-FDA, an action-queue item (f-048).','and, for a front desk reply, a `send_failed` action-queue item (f-048).'),
(SF+'f-012/specification.md','(f-022, f-023, f-045, f-046, answered by `mb-5-mgmt` f-079).','(f-022, f-023, f-045, f-046, answered by `mb-5-mgmt` f-079); `whatsapp_connect`, `whatsapp_disconnect` (f-046, answered by `mb-5-mgmt` f-074).'),
(SF+'f-012/specification.md','`plan_summary` (f-013).\n','`plan_summary` (f-013), `whatsapp_event` (f-046).\n'),
(SF+'f-045/readme.md','and decision 26 (languages) in',', decision 26 (languages) and decision 50 (the language of a spoken reply) in'),
(SF+'f-048/readme.md','(the front desk features in every product) and decision 26 (languages) in','(the front desk features in every product), decision 26 (languages) and decision 47 (the AI features of Mybizz-FDA) in'),
(FD+'architecture-reference.md','picks up a deleted or moved event and updates the booking and the lead stage.','picks up a deleted or moved event and flags the booking for the team member to reschedule or cancel, with a `booking_changed` action-queue item.'),
(FD+'architecture-reference.md','(section 12, f-048) | Further sends refused and queued for the next hour |','(f-048 rule 10) | Further sends refused; each reply stays approved, with the reason |'),
(FD+'architecture-reference.md','or by the Owner (other team members).','or by the Owner or a Manager (other team members, f-001 rule 16).'),
(FD+'architecture-reference.md','| Booking reminders: email at 24 hours and 1 hour before each confirmed booking | Every 15 minutes | f-031 |\n','| Booking reminders: email, and the front desk channel the booking came from, at 24 hours and 1 hour before each confirmed booking | Every 15 minutes | f-031 |\n| Calendar watches: `renew_calendar_watches` renews each team member\'s Google Calendar watch | Daily | f-031 |\n'),
(FD+'architecture-explainer.md','the draft either waits in the action queue for a team member or, for simple acknowledgements, goes out by itself.','the draft waits in the action queue for a team member. When the client allows it, the client\'s own approved acknowledgement goes out at once, while the draft waits.'),
(FD+'concept.md','(new lead, existing client, supplier, spam, unsupported)','(new lead, existing customer, supplier, spam, unsupported)'),
(FD+'concept.md','The same feature number and name are used in `mb-1-fda-architecture-explainer.md`, which explains how each feature is built, and in `mb-1-fda-architecture-reference.md`, which specifies each feature for the build.','The same feature number and name are used in `mb-1-fda-architecture-reference.md`, which specifies each feature for the build. `mb-1-fda-architecture-explainer.md` explains in plain language how the product is built.'),
(FD+'concept.md','`mybizz-feature-register.md`, appears in both architecture documents.','`mybizz-feature-register.md`, is used in `mb-1-fda-architecture-reference.md`.') if False else (FD+'concept.md','appears in both architecture documents.','is used in `mb-1-fda-architecture-reference.md`.'),
(FD+'concept.md','### f-007 Help button, support tickets and feedback','### f-026 Clause Builder, legal acknowledgement and consent records\n- A shared feature, designed once for every product that uses it; its home is in [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md)\n\n### f-007 Help button, support tickets and feedback'),
(BZ,'tooltips and short help videos; the Help button opens a support ticket with Mybizz.','tooltips and short help videos.\n- **f-007 Help button:** opens a support ticket with Mybizz.'),
(BZ,'- **Palettes:**','- **f-010 Palettes:**'),
]
apply(E)
