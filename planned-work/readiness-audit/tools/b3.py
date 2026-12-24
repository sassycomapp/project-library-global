from ed import *
s=lambda f:SF+f
SUBS=PL('mb-2-subs')+'features/mb-2-subs-'
def after(p,prefix,text):
    L=open(p,encoding='utf-8',newline='').read().split('\n')
    m=[l for l in L if l.startswith(prefix)]
    if len(m)!=1: print('NOT APPLIED (after)',p.replace(D,''),len(m),prefix); return
    apply([(p,m[0]+'\n',m[0]+'\n'+text+'\n')])
# ---- batch b
apply([
(s('f-016/schema.md'),'/ `consent` / `contacts_merged` |','/ `consent` / `contacts_merged` / `checkin` / `work_order` / `package` / `email_bounced` / `email_complained` |'),
(s('f-018/specification.md'),'adds a timeline event to the contact (f-016)','adds an `email_bounced` or `email_complained` timeline event to the contact (f-016)'),
(s('f-016/schema.md'),'`webchat` / `import` / `manual` |','`webchat` / `membership` / `cart` / `import` / `manual` |'),
(s('f-017/specification.md'),'with its contacts, leads, quotes and invoices.','with its contacts, leads, quotes and invoices. An invoice links to a company when its contact\'s `company_id` is that company, or when a quote of the company has it as `invoice_id`.'),
(s('f-015/specification.md'),'(f-003), `finish_onboarding` starts','(f-003), `complete_step` starts'),
(s('f-015/specification.md'),'| f-003 `finish_onboarding`, f-014','| f-003 `complete_step`, f-014'),
(s('f-019/specification.md'),"is called by f-003's `finish_onboarding`","is called by f-003's `complete_step`"),
(s('f-018/specification.md'),'| `get_email_settings`, `set_email_mode` | Owner | Mode | Settings and record checks | `not_allowed`, `confirm_mx_needed` |','| `get_email_settings` | Owner, Manager | — | Settings and record checks | `not_allowed` |\n| `set_email_mode` | Owner | Mode | Settings and record checks | `not_allowed`, `confirm_mx_needed`, `demo_read_only` |'),
(s('f-014/schema.md'),'`demo:{email}`, `ip:{address}`','`demo:{email}`, `demo_ip:{address}`'),
(s('f-012/scope.md'),"f-013's plan change and Paddle portal link, and","f-013's plan change and Paddle portal link, f-046's WhatsApp connection and disconnection, and"),
(s('f-012/specification.md'),'(f-009 rule 4), writes','(f-009 rule 4), except the Owners\' emails of `owners_changed` and the business name of `business_name_changed` (rule 7), writes'),
(s('f-012/schema.md'),'row ids, counts and codes only (scope rule 7)','row ids, counts and codes, and only where a feature names them the business name and the Owners\' emails (scope rule 7)'),
(s('f-018/tests.md'),"the usage carries yesterday's `email_volume` by kind, team inbox email included","the usage carries the month and its `email_volume` so far, `marketing` and `all`, team inbox email included in `all`"),
(s('f-012/specification.md'),'`storage_check` (f-008),','`storage_check`, `backup_status` (f-008), `email_pause` (f-018), `connect_calendar_code` (f-031),'),
(s('f-012/specification.md'),'| f-003, f-007 |','| f-003, f-007, f-013, f-022, f-023, f-045, f-046 |'),
(s('f-012/specification.md'),'(f-071, f-078).','(f-071, f-074, f-076, f-078, f-079).'),
(s('f-012/tests.md'),'every field of 1.4 arrives','every field of 1.5 arrives'),
(s('f-012/readme.md'),'the three channels between Mgmt','the channels between Mgmt'),
(s('f-012/decisions/adr-mybizz-management-visibility.md'),'Three communication patterns are implemented.','Three communication patterns are implemented here; the fourth, instance requests, is in the scope, rule 1.'),
(s('f-012/decisions/adr-mybizz-management-visibility.md'),'**Receive events** — payment failures, ','**Receive events** — '),
(s('f-012/decisions/adr-mybizz-management-visibility.md'),'Event push — payment failures, ','Event push — '),
(s('f-012/decisions/adr-mybizz-management-visibility.md'),') section 4.1.',') section 1.5.'),
(G+'adr-global/adr-tiers-model.md',') section 4.1.',') section 1.5.'),
(s('f-012/specification.md'),'| `config` (f-004): `account_state`, `usage_last_sent` | `status`, `is_suspended`, `send_heartbeat` | `suspend`, `unsuspend`, `send_heartbeat` |','| `config` (f-004): `account_state`, `usage_last_sent`, `import_pause` | `status`, `is_suspended`, `send_heartbeat`, `imports_paused` | `suspend`, `unsuspend`, `send_heartbeat`, `import_pause` |'),
(s('f-012/schema.md'),'`account_state` and `usage_last_sent` (registered by f-012)','`account_state`, `usage_last_sent` and `import_pause` (registered by f-012)'),
(s('f-003/specification.md'),'`mgmt_unreachable`','`mgmt_unavailable`'),
(s('f-010/scope.md'),"The Owner or a Manager chooses it in the setup wizard's `palette` step (f-003) and changes it","The Owner chooses it in the setup wizard's `palette` step (f-003), and the Owner or a Manager changes it"),
(s('f-014/specification.md'),'valid 10 minutes (`request_demo_code`).','valid 10 minutes (`request_demo_code`), and keeps the address, the code\'s hash and its expiry in `anvil.server.session`.'),
(s('f-016/specification.md'),'`record_contact_payment(contact, system_amount)`','`record_contact_payment(contact, system_amount, payment_id)`'),
(s('f-018/schema.md'),'Every email sent or stopped outside the team inbox;','Every email sent outside the team inbox, and every email stopped;'),
(s('f-018/schema.md'),'`transactional` / `marketing` / `system` |','`transactional` / `marketing` / `system` / `team` (`team` only when stopped or failed) |'),
(s('f-018/specification.md'),'`email_log` rows are deleted after 90 days (Baseline, Email logs).','`purge_trash_and_spam` also deletes `email_log` rows after 90 days (Baseline, Email logs).'),
(G+'specifications-global/spec-client-instance-hosting.md',"carrying the client's database size and its AI and voice spend for the month","carrying the client's database size (Mybizz's AI gateway counts the AI and voice spend itself)"),
(s('f-032/specification.md'),"f-040 (`order`), f-017 (`quote`) and product features that sell packages or memberships.","f-040 (`order`) and product features that sell packages or memberships (f-017 registers none: a quote is paid through its invoice)."),
])
after(s('f-013/scope.md'),'5. While suspended for non-payment','6_PLACEHOLDER') if False else None
L=open(s('f-013/scope.md'),encoding='utf-8').read().split('\n')
r=[l for l in L if l.startswith('5. While suspended')][0]
apply([(s('f-013/scope.md'),r,r+' A suspension for abuse or fair use closes the public website and the customer portal at once.')])
after(s('f-018/schema.md'),'| `in_reply_to` |','| `references` | string | The `References` header |')
apply([(s('f-018/schema.md'),'`anonymise`' if False else '| `created_at` | datetime | |\n','| `created_at` | datetime | |\n| `updated_at` | datetime | When the row was last changed |\n')])
after(s('f-017/specification.md'),'| `accept_quote`, `decline_quote` |','| `list_my_quotes`, `get_quote`, `download_quote_pdf` | Customer: own quotes; `get_quote` and `download_quote_pdf` also anyone with the token | `quote_id` or `token` | The quotes, the quote or its PDF | `not_allowed`, `not_found`, `expired`, `superseded`, `rate_limited` |')
apply([(s('f-017/tests.md'),'Run erasure (f-009), then an access request for another of its former contacts','Run an access request for that contact, then erasure (f-009)')])
# ---- batch c
apply([
(s('f-003/specification.md'),'pushes `onboarding_completed` to Mgmt,','pushes `onboarding_completed` to Mgmt, in the platform applications starts f-019 `load_ready_made`, f-022 `first_website_text` and f-015 `load_sample_set`,'),
(s('f-023/specification.md'),'A named contact is matched as in 1.6 step 2.','A named contact is matched as in 1.5 step 2.'),
(s('f-023/specification.md'),"with every person's name replaced by a label (`person_1`, `person_2`), and the instance puts the names back","with every person's name, email address and telephone number replaced by a label (`person_1`, `person_1_phone`), and the instance puts them back"),
(s('f-031/specification.md'),'the voice questions (the schedule','the screen `bookings` (`register_voice_screen`), the voice questions (the schedule'),
(s('f-032/specification.md'),'with f-023 the payments, revenue and outstanding-invoice voice questions,','with f-023 the screen `invoices`, filtered to unpaid (`register_voice_screen`), the payments, revenue and outstanding-invoice voice questions,'),
(s('f-019/specification.md'),'| `register_insight("campaign_results", …)` (f-023) | At start-up | Registers the campaign-results insight','| `register_insight("campaign_results", …)`, `register_voice_screen("campaigns", …)` (f-023) | At start-up | Registers the campaigns screen and the campaign-results insight'),
(s('f-030/specification.md'),'the `blog_post_count` insight (f-023 `register_insight`),','the `blog_post_count` insight (f-023 `register_insight`), the screen `blog_editor` (f-023 `register_voice_screen`),'),
(s('f-019/specification.md'),'per recipient of its segment,','per recipient of its segment, leaving out the contacts of 1.3 step 4,'),
(s('f-019/specification.md'),'`paused`, `suspended`, `test_copy` and `consent_pending` leave it','`paused`, `suspended`, `test_copy`, `demo` and `consent_pending` leave it'),
(s('f-019/tests.md'),"the restricted one is not enrolled; the others' enrolments end with their reasons","the restricted one and the sample are not enrolled; the other two enrolments end with their reasons"),
(s('f-008/specification.md'),'`history/consents/`','`consents/{policy_key}/`'),
(s('f-024/specification.md'),'the photo is stored in R2.','the photo is stored in `testimonials.photo`.'),
(s('f-024/specification.md'),'| Cloudflare R2 | Testimonial photos | The testimonial saves without the photo, with a message |','| Cloudflare R2 | Not used: testimonial photos are stored in `testimonials.photo` | — |'),
(s('f-024/specification.md'),'`register_personal_data("reviews", ["rating", "comment", "subject"])`; on erasure','`register_personal_data("reviews", find_fn, "delete")`, found through the contact; on erasure'),
(s('f-004/specification.md'),'`business_profile.enable_comments` (f-030).','`business_profile.enable_comments` (f-030), and, in the products with f-024, `review_requests_on` (f-024).'),
(s('f-004/specification.md'),'| `legal_pages` | Legal pages | f-026.1 | Owner |','| `legal_pages` | Legal pages | f-026.1 | Owner, Manager |'),
(s('f-021/specification.md'),'the tasks-due and overdue-tasks questions','the tasks-due, open-tasks and overdue-tasks questions'),
(s('f-031/specification.md'),'`acceptance_required`','`acceptance_needed`'),
(s('f-025/specification.md'),'booking, order, payment, quote or membership and no','booking, order, payment, accepted quote or membership and no'),
(s('f-022/tests.md'),'Ceiling £10 equivalent;','Ceiling $10;'),
(s('f-022/tests.md'),'One email to the Owner with the figure','One email to each Owner with the figure'),
(s('f-022/scope.md'),'Mgmt emails the Owner with the figure','Mgmt emails every Owner with the figure'),
])
after(s('f-008/specification.md'),'| `returns/{return_id}/`' if False else '| `exports/` |','')  if False else None
apply([(s('f-008/specification.md'),'| `exports/` | Data exports','| `consents/{policy_key}/{year}/{month}/` | Consent records moved out of the table | The nightly run (f-026) |\n| `legal/{policy_key or slug}/` | Published policy versions | f-026 |\n| `captures/` | Files offered for download by a lead form | f-020 |\n| `exports/` | Data exports')])
apply([(s('f-005/specification.md'),'| Open the policies to review and publish again | All |\n','| Open the policies to review and publish again | All |\n| `reviews_awaiting` | Reviews awaiting approval | f-024 | Open the reviews | mb-2-subs, mb-3-cs, mb-4-ecom |\n')])
after(s('f-016/schema.md'),'| `company_id` | link → companies | Optional (f-017) |' if False else '| `company` | string |','| `referred_by_id` | link → contacts | Optional; the contact who referred this person (f-023.15); shown on the contact form |')
after(s('f-022/specification.md'),'| `config` (f-004): `ai_preset`','| `config.ai_fallback` (f-004) | `run_assist`, `ai_request` | `ai_request`, `test_ai_key`, the monthly reset |')
L=open(s('f-049/specification.md'),encoding='utf-8').read().split('\n')
r=[l for l in L if l.startswith('Server-only: `decide`')][0]
apply([(s('f-049/specification.md'),r,r+' At start-up f-049 calls f-023 `register_briefing_line("flagged", …)` with the open high-priority items the user may see.')])
after(s('f-040/specification.md'),'Server-only: `register_order_item`','\nAt start-up, in Mybizz-Ecom, f-040 registers with f-023 `register_voice_question` and `register_briefing_line` the orders waiting to be shipped.')
after(SUBS+'f-051/specification.md','7. f-051 writes `membership_summary`','8. At start-up f-051 registers with f-023 `register_voice_question` and `register_briefing_line` the membership renewals and the overdue members.')
