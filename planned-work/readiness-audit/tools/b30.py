"""Reader q (hosting, activation, deployment, security and compliance specifications), 2026-12-24. Run once from tools/."""
import ed
G = ed.G; SF = ed.SF
S = G + 'specifications-global/'
def L(p, t=None): return f'[[[default:{p}' + (f'|{t}' if t else '') + f']]](C:/dev/project-library-global/{p}.md)'
def M(p): return f'[[[mb-5-mgmt-project-library:{p}]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/{p}.md)'
def REF(s): return ed.PL(s) + f'docs-local/{s}-architecture-reference.md'
F = lambda n, f='specification': L(f'shared-features/shared-f-{n}/{f}')
F71 = M('features/mb-5-mgmt-f-071/specification')
E = []
def e(p, o, n): E.append((p, o, n))

p = S + 'spec-regulatory-compliance-baseline.md'
e(p, "Client data is hosted in London. The United Kingdom holds an adequacy decision from the European Union, so data from clients in the European Union may be held there without further transfer safeguards.",
     "The application servers and the database service that hold client data are in Germany, inside the European Union. Data of clients in the United Kingdom may be held there under the United Kingdom's adequacy regulations for the European Economic Area.")
e(p, "the identity of the Mybizz user who did it", "its cause or the Mybizz user who did it")

p = S + 'spec-client-app-and-deploy.md'
e(p, "database size, AI and voice spend, health", "database size, usage figures, health")
a = "once per local date | Hourly | f-005 |"
e(p, a, a + "\n" + "\n".join([
 "| Vault summary: `vault_monthly_summary` emails the previous month's Vault events | 1st of the month at 06:00 | f-002 |",
 "| Vault key age: `vault_age_check` | Daily at 06:00 | f-002 |",
 "| Help messages: `send_help_outbox` | Every 15 minutes | f-007 |",
 "| Rate limits: `clean_rate_limits` | Hourly | f-009 |",
 "| Lifecycle stages: `update_lifecycle_stages`, once per local date | Hourly | f-016 |",
 "| Email clear-out: `purge_trash_and_spam` | Nightly | f-018 |",
 "| Email events: `retry_ses_events` | Every 5 minutes | f-018 |",
 "| Website chat: `purge_anonymous_chats` | Daily | f-044 |",
 "| Front desk: `escalate_items` | Hourly | f-049 |"]))

def rows(*r): return "".join(f"| {a} | {b} | {c} |\n" for a, b, c in r)
quote = ("Quote expiry: `expire_quotes`", "Hourly", "f-017")
review = ("Review requests: `send_review_requests`", "Hourly", "f-024")
blog = ("Blog: `publish_scheduled_posts`", "Every 15 minutes", "f-030")
stripe = [("Stripe status: `refresh_stripe_status`", "Daily", "f-032"),
          ("Stripe events: `retry_stripe_events`", "Every 5 minutes", "f-032"),
          ("Tax: `refresh_tax_display` (once per local date) and `refresh_tax_numbers`", "Hourly", "f-033"),
          ("Disputes: `remind_disputes`", "Hourly", "f-036")]
down = ("Downloads: `release_downloads`", "Hourly", "f-041")
ship = [("Shipment tracking: `check_tracking`", "Daily at 05:30", "f-042"),
        ("Courier events: `retry_easyship_events`", "Every 5 minutes", "f-042")]
watch = ("Calendar watches: `renew_calendar_watches` renews each team member's Google Calendar watch", "Daily", "f-031")
front = [("Lead follow-up: `run_followups`", "Hourly", "f-021"),
         ("Device check: `check_sms_device`", "Every 15 minutes", "f-047")]
add = {
 'mb-2-subs': rows(("Unpaid holds: `release_expired_holds` cancels each booking whose payment hold has expired", "Every 5 minutes", "f-031"),
                   watch, quote, review, blog, *stripe, ("Subscription notices: `send_subscription_notices`", "Hourly", "f-037"), down, *ship, *front),
 'mb-3-cs': rows(watch, quote, review, blog, *stripe, down,
                 ("Work files: `remove_expired_work_files`, once per local date", "Hourly", "f-055"), *front),
 'mb-4-ecom': rows(quote, review, blog, *stripe, down, *ship,
                   ("Price lists: `advance_price_lists`", "Every 5 minutes", "f-059"),
                   ("Return photos: `remove_return_photos`, once per local date", "Hourly", "f-063"),
                   ("Discounts and sales: `advance_discounts`", "Every 5 minutes", "f-064"),
                   ("Product feeds: `build_feeds`", "Hourly", "f-066"),
                   ("Gift cards: `send_gift_cards`", "Every 15 minutes", "f-067"), *front)}
auto = "| Automation: runs each due automation rule and task reminder | Every 15 minutes | f-021 |\n"
for slug, text in add.items():
    e(REF(slug), auto, auto + text)

p = S + 'spec-client-activation-runbook.md'
e(p, "**Applies to:** Every new client onboarding. No exceptions. Complete all steps in order.",
     "**Applies to:** Every new client onboarding. No exceptions. mb-5-mgmt's **New client** action runs the automatic work of Phases 1 to 3 and Step 10 as one job, in the order of " + F71 + " section 1.2; the steps below group that work by subject. Complete the other steps in order.")
e(p, "- [ ] The client's primary contact email and phone number are recorded in mb-5-mgmt", "- [ ] The client's primary contact email is recorded in mb-5-mgmt")
e(p, "added its domain to Cloudflare DNS, and", "added its domain to Cloudflare DNS (not Mybizz-FDA), and")
e(p, "1. Generate a unique Bearer token for this client instance (use a cryptographically secure method)\n",
     "1. New client generates a unique Bearer token and an event push token for this client instance (cryptographically secure)\n")
e(p, "section 1.1)\n\n### Step 7",
     "section 1.1)\n4. Store the event push token in the client's settings file (`event_push_token`); Mgmt keeps its SHA-256 hash\n\n### Step 7")
e(p, "the container size, the activation date and the state `active`.",
     "the container size, the activation date and the state `active`, at the job's `finish` step, after the Owner account (Step 9). Before that, New client writes `mgmt_endpoint`, `r2_bucket` and `ses` with `set_platform_config`, creates the wizard steps (`create_wizard_steps`) and sends the platform settings.")
e(p, "GET [base_url]/management/health", "POST [base_url]/_/api/management/health")
e(p, "In the client instance:\n\n1. Create the Owner user account",
     "New client calls `create_owner_account` (f-001) in the client instance, which emails the set-password link:\n\n1. Create the Owner user account")
e(p, "### Step 10 — Domain\n", "### Step 10 — Domain (not Mybizz-FDA, which New client gives `{instance_name}.fda.mybizz.live`)\n")
e(p, "### Step 11 — Payment Gateway\n", "### Step 11 — Payment Gateway (not Mybizz-FDA)\n")
e(p, "- [ ] A test email sent to an address on the client's domain arrives in the instance's inbox",
     "- [ ] Domain mailboxes: an email sent to an address on the client's domain arrives in the instance's inbox. Forwarding: an email forwarded to the instance's inbound address arrives")
e(p, "the monthly price in the client's currency, before tax, billed by Paddle, month to month, cancel at any time, effective at the end of the paid month",
     "the plan's price, monthly or annual, in the client's currency, before tax, billed by Paddle, cancel at any time, effective at the end of the paid month or year")
e(p, "- [ ] Activation checklist filed in mb-5-mgmt", "- [ ] The New client job is `done` in mb-5-mgmt, with its steps (f-071 `get_jobs`)")

p = S + 'spec-client-instance-hosting.md'
e(p, "Mybizz's own sign-in keys, for each sign-in method the application uses", "Left unset: no sign-in method that needs them is switched on (f-001 specification 1.1)")
e(p, "Mgmt runs **Add server** first.", "Mgmt starts **Add server**, and waits for it only when no server has room.")
e(p, "| 10 | 1 | £69.96 | £116.22 | £186.18 |", "| 10 | 2 | £139.92 | £116.22 | £256.14 |")

p = S + 'spec-deployment.md'
e(p, "4. **Back up** every client instance to its own R2 bucket", "4. **Back up**: Mgmt calls each client instance's `pre_release_backup` as it moves it (step 10)")
e(p, "| Before a release (Step 42) | Every client instance copies its data to its own R2 bucket |",
     "| Before an instance is moved to a release (Step 44) | Mgmt calls the instance's `pre_release_backup` |")
e(p, "settings and keys in Mgmt's Vault", "encrypted settings copies in Mgmt's database, their private key in the developer's password manager")
s = open(p, encoding='utf-8').read()
i = s.index("1. The developer starts **Rebuild** in Mgmt.\n"); j = s.index("3. Through each server's runner", i)
one = "1. The developer starts **Rebuild** in Mgmt.\n"
two = s[i + len(one):j]
e(p, one + two, "1." + two[2:] + "2. The developer enters the new service's address and provisioning role in Mgmt's Vault, then starts **Rebuild** in Mgmt.\n")

e(S + 'spec-five-app-architecture-model.md', "For high-risk releases, a staged rollout moves a subset of clients first, with the remainder following once stability is confirmed",
     "Every release is staged: the test client instance, then 10% of client instances, then all the others")

p = S + 'spec-security-architecture.md'
e(p, "management tokens stored encrypted in mb-5-mgmt's client\n  registry.", "management tokens stored encrypted in Mgmt's Vault; the\n  client registry holds none.")
e(p, "invalid tokens receive HTTP 403.", "invalid tokens receive HTTP 401.")
e(p, "credentials and keys only in the Vault", "the client's credentials and keys only in the Vault, platform credentials only in the instance's settings file (f-002 rule 2)")
e(p, "- **GDPR applies conditionally** — if an app serves EU customers (determined by actual client\n  base, not fixed at build time).",
     "- **UK GDPR applies to every app**; the client's own privacy law, the EU GDPR included, applies\n  as the Baseline sets out.")
e(p, "in\n  `specifications/`).", "in\n  `specifications-global/`).")
e(p, "- **PCI DSS applies** — Mybizz processes payments via Stripe, placing\n  it in SAQ A scope per the Mybizz-wide standard.",
     "- **PCI DSS applies** to an app that takes card payments through the client's own Stripe\n  account, in SAQ A scope; Mybizz-FDA takes none.")
e(G + 'test-suite/ts-catalogue.md', "403", "401")

a = "**Example:** Daily revenue is not queried from `appointments` joined with `payments` on\nevery dashboard load. A daily task computes `daily_revenue` and writes one row to\n`daily_metrics`. The dashboard reads a single pre-computed row."
e(S + 'spec-observability.md', a, "**Example:** Daily revenue is not queried from `payments` on every dashboard load. The hourly\ndashboard run writes the day's `total_revenue` to `daily_summary`, and the dashboard reads that row.")

p = SF + 'f-021/scope.md'
s = open(p, encoding='utf-8').read()
i = s.index("17. Screens are in the user's language"); line = s[i:s.index('\n', i) + 1]
e(p, line, line + "18. A completed task is deleted 90 days after it was completed (regulatory compliance baseline); an open task is kept.\n")
p = SF + 'f-021/tests.md'
s = open(p, encoding='utf-8').read()
i = s.index('| f-021-AT-21 |'); line = s[i:s.index('\n', i) + 1]
e(p, line, line + "| f-021-AT-22 | A task completed 91 days ago, one completed 89 days ago and an open task a year old | The nightly storage run | Only the task completed 91 days ago is deleted | 18 | LG |\n")
e(SF + 'f-008/specification.md', "data requests closed for 2 years are deleted,", "data requests closed for 2 years and tasks completed more than 90 days ago (f-021 rule 18) are deleted,")

ed.apply(E)
