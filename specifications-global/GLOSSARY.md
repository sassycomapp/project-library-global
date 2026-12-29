---
title: "GLOSSARY"
updated: "2026-12-28"
doc-id: "mb-eadd0899"
type: specification
tags: ["documents", "business"]
aliases: ["mb-eadd0899"]
---
# Mybizz — Common Glossary

The domain glossary of every term common to the Mybizz projects (`mb-1-fda`, `mb-2-subs`, `mb-3-cs`, `mb-4-ecom`) and to `mb-5-mgmt`. Each term is defined here once, so that every project, step, document and agent means the same thing by it. Each project's own `GLOSSARY.md` holds only that project's trade terms and links here. The names of the things Mybizz builds and stores (documents, repositories, apps, code and PDLF terms) are fixed in [[[default:specifications-global/spec-nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md). It is written at PDLF's Step 16 (domain modelling), in the format of Matt Pocock's `domain-modeling` skill, and is a glossary only: no implementation detail.

## Language

### The parties

**Client**:
The business or individual that subscribes to a Mybizz application and is given its own client instance. In Mybizz-CS it is the business whose records, customers and money the application holds.
_Avoid_: using "client" for the person the client's business serves.

**Customer**:
A client's own customer, who uses the client's instance. In Mybizz-CS: the person who books an appointment, orders delivered work, buys a package, accepts a quote or signs in to the customer portal.
_Avoid_: client, buyer, account.

**Contact**:
One person a client's business knows, recorded once, whatever the person becomes later: a lead, a customer, or inactive.
_Avoid_: customer (for the record as a whole), account.

**Lead**:
A prospective customer of a client's business, captured from a form, enquiry or email and created together with its contact in one step; it becomes a customer or is archived.
_Avoid_: prospect, enquiry.

**Practitioner**:
A team member of a client's business who delivers a service and keeps a calendar. An Owner or Manager who also delivers is a practitioner too.
_Avoid_: provider (an outside service), staff member (when the delivering person is meant), resource (for a person).

**Provider**:
An outside service a client connects with the client's own account, such as Stripe, Stripe Tax, Easyship or Cloudflare.
_Avoid_: provider for a person who delivers a service (that person is a practitioner).

**Company**:
A business customer of a client's business, grouping that business's contacts.
_Avoid_: account, organisation.

**Roles**:
Owner, Manager, Admin, Staff and Customer — the same five roles in every application, as this glossary fixes them.
_Avoid_: inventing a sixth role or renaming one per app.

**Mybizz**:
The business that builds and sells the Mybizz applications. The developer, David, runs Mybizz.
_Avoid_: owner (for Mybizz or for the developer).

**The developer**:
David, who runs Mybizz.
_Avoid_: owner (for Mybizz or for the developer).

**Owner**:
The role of each person responsible for a client instance: the client who signed up, once onboarded, and every co-owner an Owner appoints (f-001). Never Mybizz and never the developer.
_Avoid_: administrator, boss.

**User**:
A person with a sign-in to a client instance, holding exactly one role: Owner, Manager, Admin, Staff or Customer. A customer with a portal sign-in is a user with the Customer role; a visitor is never a user; a client is a business, never a user; Mybizz and the developer are not users of a client instance.
_Avoid_: user where one role is meant — name the role.

**Team member**:
A user with the role Owner, Manager, Admin or Staff: the client's own people.
_Avoid_: staff (for the whole team — Staff is one role).

**Visitor**:
Someone viewing a client's public website without signing in.
_Avoid_: guest (for a signed-in person), user.

**Prospect**:
A business trying the demo apps or considering Mybizz, before it becomes a client.
_Avoid_: lead (a captured prospect inside a client's business), demo user.

**Demo prospect**:
A prospect signed in to a demo app, whose account is removed at the nightly reset.
_Avoid_: test user, sample user.

### Money

**System currency**:
The client's one currency for books, reports and tax returns, chosen at onboarding and fixed once confirmed; every price is set in the system currency (f-034).
_Avoid_: base currency, default currency, account currency.

**Display currency**:
The currency a customer sees and pays in, set by the client's storefront choice: the system currency, one nominated currency, or the currency of the customer's region. The system currency is unchanged (f-034).
_Avoid_: local currency, second currency.

**Expense**:
Money the client's business has spent: supplier, amount with its tax, receipt image kept in the client's storage; recorded or void, and a void expense is left out of every report and export; never deleted.
_Avoid_: cost, outgoing, receipt (the receipt is the image).

**Expense category**:
One of the spend categories an expense belongs to, seeded with common ones and editable.
_Avoid_: cost centre, chart of accounts.

**Tax**:
The client's business tax settings — the tax country, whether the business is registered, a label such as VAT, GST or Sales Tax, and an optional registration number. Stripe Tax gives each rate, fixed onto the invoice or quote at issue.
_Avoid_: VAT, GST as system terms (they are labels).

### Relationships and outreach

**Contact event**:
One recorded thing that happened with a contact — a booking, order, payment, email, enquiry, note, review, no-show, quote or a lead's stage move — pointing at the row it came from.
_Avoid_: activity feed entry, history entry.

**Timeline**:
A contact's history: its contact events in order.
_Avoid_: activity log (the instance's own audit trail), feed.

**Enquiry**:
Any message from someone wanting something from the client, sent by the enquiry form, email, webchat, WhatsApp or SMS. One sent through the enquiry form carries name, email, phone and a message of at most 1,000 characters (f-020.1); the front desk answers enquiries (f-048).
_Avoid_: contact request, message thread.

**Segment**:
A named set of contacts chosen by rules — prebuilt or custom — that campaigns send to; its contact count is recalculated nightly.
_Avoid_: list, group, tag (a tag is one rule inside it).

**Task**:
A piece of work for a contact, assigned to a team member, with a due date; created by hand, by an automation, by voice, or by the system; done when completed.
_Avoid_: to-do, reminder (a reminder is an email the system sends).

**Automation rule**:
When a trigger event happens and conditions are met, take actions: create a task, send an email, enrol the contact in a sequence, add a tag.
_Avoid_: workflow, trigger (the trigger is the rule's event).

**Automation run**:
One execution of an automation rule for one triggering event — one run per rule and trigger — recorded as success, skipped or failed.
_Avoid_: job, execution.

**Campaign**:
An email campaign of one of two kinds: a sequence (a series of emails sent over days to each contact in it) or a broadcast (one email to many); draft, scheduled, sending, active, paused or completed; sent to a segment, or to every contact that has not opted out; clicks, unsubscribes, conversions and revenue tracked; opens are not.
_Avoid_: newsletter (a broadcast is the term), drip.

**Enrolment**:
A contact's place in a sequence: enrolled, completed or exited, with the day it reached.
_Avoid_: subscription, membership, signup.

**Email address**:
One address on the client's own domain, of two kinds: personal (one team member's own, seen by them) or desk (shared by the team members who belong to it).
_Avoid_: mailbox, sender.

**Desk**:
A shared email address, such as help@ or accounts@, read and sent from by the team members who belong to it.
_Avoid_: shared inbox, role account.

**Team Inbox**:
Where the team reads and replies: each member sees their own addresses and their desks, and no one else's.
_Avoid_: inbox (alone, for the Team Inbox), shared inbox.

**Email message**:
One email the instance holds — received, sent or drafted — with folders inbox, drafts, sent, archive, spam and trash; Trash is deleted for good after 30 days; a body older than 90 days moves to the client's storage with its row kept as an index.
_Avoid_: email (when the record is meant), thread (a conversation groups messages; the record is the message).

**Unassigned**:
The state of an email message that belongs to no address yet; the Owner moves it to an address or a desk.
_Avoid_: orphan, no mailbox.

**Suppression**:
An email address blocked from further mail, in scope: a hard bounce or a complaint suppresses every email; an unsubscribe suppresses marketing email only.
_Avoid_: blocklist, opt-out (the opt-out is the act; the suppression is the state).

**Email template**:
A ready-made email of the client's business — a confirmation, reminder, invoice, receipt and the rest — held one per language.
_Avoid_: snippet, draft, campaign email (a campaign email is written in its campaign).

**Lead capture**:
A form on a page of the Mybizz website or a landing page that captures a lead — the lead and its contact created together in one step — with an offer, an optional download and an optional sequence (f-020.2). The landing page around it has its own template (f-028).
_Avoid_: signup form, opt-in.

**Enquiry form**:
The form a visitor uses to send the business a message, on the client's own website by one line of code or on the Mybizz website's contact page; each enquiry becomes a contact, a lead and a front-desk message (f-020.1).
_Avoid_: web form (the channel name of the message), contact form.

**Event registration**:
A landing page template (f-028) where a visitor books a place in one group session, offered in products with group sessions (f-031.3); the template name is `event_registration`.
_Avoid_: event (an event is out of scope), booking.

**Review**:
A customer's star rating from 1 to 5 and optional comment, given after a review request; shown on the public website once the client approves it (f-024).
_Avoid_: testimonial, feedback.

**Testimonial**:
A recommendation the client types in itself, shown on the public website as provided by the business (f-024).
_Avoid_: quote, review.

### The front desk

**Front desk**:
The part of a client instance that receives the enquiries of a client's business on every channel, answers them under the approval mode and hands the team what needs a person.
_Avoid_: bot, assistant (for the whole front desk), helpdesk.

**Channel**:
One way a message reaches the client's business and is answered: web enquiry form, email, webchat, WhatsApp or SMS.
_Avoid_: source, integration.

**Channel status**:
Whether one channel is connected and working.
_Avoid_: health check, connection state.

**Conversation**:
The messages between one contact and the client's business on one channel, in order.
_Avoid_: thread, chat (for channels other than webchat).

**Burst**:
Messages one person sends in quick succession, answered together as one.
_Avoid_: batch, group.

**Draft reply**:
A reply that has been written and not yet approved or sent.
_Avoid_: suggestion, proposed answer.

**Approval mode**:
The client's choice of how replies leave: approve-before-send, where a team member approves each reply, or autonomous, where only approved fixed texts are sent without approval.
_Avoid_: auto mode, autopilot.

**Acknowledgement**:
The approved fixed text that tells a sender their enquiry has arrived.
_Avoid_: auto-reply, autoresponder.

**Superseded draft**:
A draft reply replaced because the person sent a further message before it was approved.
_Avoid_: stale draft, cancelled draft.

**Action queue**:
The team's home screen: every item that needs a person, so that nothing waits unseen.
_Avoid_: inbox, to-do list, task list.

**Action item**:
One entry in the action queue: open, snoozed, done or dismissed.
_Avoid_: task, ticket, alert.

**Front desk assignee**:
The team member who is told of a waiting reply when no one else is assigned to it.
_Avoid_: default user, duty person.

**Urgent enquiry**:
An enquiry that the team is told of at once because it cannot wait.
_Avoid_: priority enquiry.

**High-value enquiry**:
An enquiry whose stated budget reaches the figure the client has set.
_Avoid_: hot lead, VIP.

**Opt-out**:
A person's instruction, such as STOP, that ends automated messages to them.
_Avoid_: unsubscribe (that is for marketing email).

**Follow-up**:
A further message to a lead that has not moved on, due on a set date.
_Avoid_: chaser, drip.

**Webchat session**:
One visitor's chat on the client's website, kept for 30 days.
_Avoid_: visit, chat room.

**Knowledge pack**:
The approved facts about the client's business that a draft reply may state.
_Avoid_: knowledge base, training data.

**FAQ**:
A question and its approved answer: draft, approved or archived.
_Avoid_: help article.

**Saved reply**:
An approved ready-made answer that a team member or a draft reply can use.
_Avoid_: canned response, snippet, email template.

### Content and legal

**Public website**:
Everything a visitor sees at the client's own address without signing in.
_Avoid_: site, front end.

**Page**:
One editable page of the public website — home, about, contact, services, a service's detail, and the legal pages.
_Avoid_: post (a blog post is not a page), site.

**Edit mode**:
How the Owner and Manager edit the public website's pages from inside the application; every save is recorded in the audit trail.
_Avoid_: editor, draft mode.

**Homepage template**:
One of the ready-made shapes of the public home page, set by the product's layouts feature.
_Avoid_: theme, layout.

**Homepage section**:
One arranged block of the home page — hero, services, booking, video and the rest.
_Avoid_: block, widget.

**Blog post**:
An article the client publishes, filed in one or more blog categories.
_Avoid_: article, news item.

**Blog category**:
A filing category of the blog.
_Avoid_: tag, topic.

**Comment**:
A visitor's remark on a blog post, shown only after the client approves it, where comments are switched on.
_Avoid_: review, reply.

**Media file**:
A website image the instance holds in the client's media library (f-029); the client keeps the original. The same table holds an order's brief and delivery files.
_Avoid_: upload, attachment (an email attachment is a message part).

**Palette**:
The colour scheme the client picks from the named palettes for its whole application.
_Avoid_: theme, brand.

**Clause Builder**:
Where the client builds its own policies from Mybizz's suggested clauses and its own, and publishes them (f-026).
_Avoid_: contract builder, template editor.

**Domain**:
The client's own domain name, which its public website and its email use; the Settings tab of that name shows its website and email records.
_Avoid_: email domain, website domain.

**Legal document**:
A policy the client publishes from the Clause Builder: the Privacy Policy, the Terms and Conditions, the Cookie Policy, a policy its product adds, or one the client names; publishing raises its version and keeps a copy of the published text in the client's storage. Every policy is optional.
_Avoid_: terms (alone), Terms of Service (the client's document is the Terms and Conditions).

**Legal acknowledgement**:
The Owner's recorded, one-time acceptance that the business alone is responsible for its policies and its legal obligations.
_Avoid_: consent (that is the customer's or visitor's choice), agreement.

**Client service agreement**:
Mybizz's own terms with its clients — the agreement between Mybizz and the subscribing business. It is never the client's own document.
_Avoid_: Terms of Service (never call the client's document this).

**Consent record**:
One record of a person's choice or acceptance: a cookie choice (the visitor's, anonymous — a consent number, the choice, the version, the time) or the acceptance of the Terms and Conditions and Privacy Policy (carrying the contact) made at a booking, an order, a package purchase, an online payment, portal sign-up or quote acceptance. Cookie records are kept two years, acceptance records seven.
_Avoid_: consent log, GDPR record.

**Cookie banner**:
The notice that asks every first visitor before any embedded map or video loads — Accept all, Refuse all, More info — and loads placeholders when they refuse.
_Avoid_: cookie popup, GDPR banner.

**Consent cookie**:
The first-party necessary cookie that remembers a visitor's choice so the banner does not ask again until 12 months pass or a new version is published.
_Avoid_: tracking cookie (it is a necessary first-party cookie).

### Mybizz's billing

**Plan**:
Which way a client pays Mybizz for its client instance: the monthly or annual plan (Mybizz Front Desk Assistant: monthly only), or on a platform application the monthly or annual Enterprise plan; chosen at registration and changed through Paddle's customer portal.
_Avoid_: tier, package.

**Subscription**:
The client's agreement with Mybizz, held in Paddle, on one plan — monthly or annual; its status is the subscription status.
_Avoid_: membership, contract.

**Monthly plan**:
One month at a time, billed in advance, no contract; the client can leave at the end of the paid month.
_Avoid_: pay-as-you-go, rolling plan.

**Annual plan**:
Twelve months for the price of ten, billed in advance once a year; the plan the referral credit rewards and applies to.
_Avoid_: yearly plan, annual subscription.

**Renewal**:
The start of the client's next paid month or year, when the plan is billed again — the date the Plan and billing page shows.
_Avoid_: anniversary, rebill, expiry.

**Assisted setup**:
The paid, one-off service where Mybizz takes the Owner through the setup wizard on a call, at one month's subscription price, paid once. Mybizz-FDA sells no assisted setup.
_Avoid_: setup fee, onboarding service, professional services.

**Merchant of Record**:
Paddle, in its role for Mybizz: it bills each client, takes the payment, issues the tax invoice and is the seller of record — so Mybizz never takes a client's card details.
_Avoid_: payment processor, gateway (the gateways take the clients' customers' card payments), billing provider.

**Referral**:
The fact that a new client registered through a referring annual client's link or code, recorded by the management app as one row in one of four states: pending — registered, no annual payment yet, or on the monthly plan; confirmed — the referred client's first annual payment has completed, which makes one credit; used — the credit has been taken off a renewal of the referring client; void — the referred client left Mybizz while pending, or the referring client lost the credit by leaving or by moving to the monthly or Enterprise plan. A refund of the first annual payment returns the referral to pending; a client that moves from the monthly plan to the annual plan confirms its referral at the first annual payment.
_Avoid_: affiliate, invite, code (alone, for the whole referral).

**Referral credit**:
The reward: one month off the referring client's next annual renewal for each confirmed referral, at most five per renewal, never paid in cash; set as one flat discount on the referring client's subscription, in the subscription's currency, for the next billing period only.
_Avoid_: session credit (a package session), discount (alone), cashback.

**Reserve**:
The confirmed credits beyond the five a renewal can take — kept for the next renewal, replacing a confirmed credit that a refund returns to pending, and carried forward.
_Avoid_: bank, balance (a customer package has a balance of sessions).

**Referral kit**:
The ready-made sharing material an annual client uses: its referral link; posts for LinkedIn, Facebook, X and WhatsApp; an email banner added to its campaign emails (sequences and broadcasts); and a badge and a pop-up for its public website — each switched on and off by the client, the badge and pop-up off until switched on.
_Avoid_: affiliate programme, referral programme material.

**Referral link**:
The client's own address, at Mybizz's domain, which opens Mybizz's registration with the code filled in.
_Avoid_: affiliate link, invite link.

**Referral code**:
The code itself, which a new client may also type at registration. The referring client sees the referred business's name and whether it has subscribed.
_Avoid_: promo code, voucher.

**Plan summary**:
The one-row picture of the client's plan, its next renewal and its referrals, written by the management app daily and after every change, shown on the Owner's Plan and billing page. Its amounts are display text in the subscription's currency, exactly as Paddle states them — they are not money records of the client's business.
_Avoid_: billing summary, invoice (the mock-up is a preview, not an invoice).

**Mock-up invoice**:
The preview on the Plan and billing page of the next annual renewal: twelve months at the plan price, the annual saving of two months, one month off for each confirmed referral (at most five), then the total as Paddle previews it, before tax — and below the total, each pending referral by the referred business's name, the confirmed referrals in reserve, and the referral link.
_Avoid_: draft invoice (a draft invoice is a real one), sample invoice.

**Plan and billing**:
The Owner-only Settings tab: the client's plan, its renewal, the mock-up invoice, and the referral kit.
_Avoid_: billing page, subscription page.

### The platform

**Blank client template**:
The client app every client instance runs — the schema, one startup module, the schedule, with the master template as its dependency — and which never holds a form, a server module or a secret of its own.
_Avoid_: empty app, client shell.

**Release image**:
The built image of the master template and the blank client template at one release, which every client instance runs.
_Avoid_: build, deployment.

**Release**:
One approved, tagged release of the development workspace, copied into the master template and built into the release image; it reaches every client instance through the management app's Release action, and after the first release it only ever adds tables and nullable columns.
_Avoid_: deploy.

**Provisioning**:
The management app's New client action: it creates the client's container and database from the release image, writes the instance's encryption key and platform credentials into its settings (f-002), and sets up the client's email sending.
_Avoid_: onboarding (onboarding is the Owner's wizard), setup (assisted setup is a paid service).

**Sample data**:
The demonstration records of a sample business in the client's trade, loaded when the onboarding wizard finishes and each recorded so it can be removed exactly (f-015); sample records are never sent, paid, published or exported.
_Avoid_: test data, demo data (the demo apps have their own), dummy.

**Clear sample data**:
The Owner's action that removes every recorded sample row, empties the links from real rows, and recomputes the summaries.
_Avoid_: reset (the demo apps reset; this clears), delete.

**Demo app**:
One of the three public applications, one per platform application, where a prospect tries the whole product without paying — there is no free trial.
_Avoid_: trial (there is none), sandbox.

**Demo mode**:
The flag inside an app that makes it a demo: email is delivered only to the signed-in demo prospect, payments run on the gateways' test keys, and the nightly reset removes the prospect's account and restores the sample state.
_Avoid_: test mode (that is the gateways'), staging.

**Secret**:
One credential an instance keeps encrypted, masked on every read, never logged and never round-tripped: a client's key in the Vault, or a platform credential in the instance's settings (f-002).
_Avoid_: key (alone), password, credential (as the stored item).

**Audit log**:
The instance's record of who did what, when, and what changed — before and after — for every significant action; written by the server; no role can change it; the last 30 days stay in the instance and older rows move to the client's storage nightly.
_Avoid_: activity log (the schema's name is the implementation), event log.

**Rate limit**:
The per-identifier counter that refuses too-frequent requests — ten a minute from a signed-out address, a hundred a minute for a signed-in user — and also locks sign-in after repeated failures and the Vault after five wrong codes.
_Avoid_: throttle, quota.

**Heartbeat**:
The report every client instance sends the management app every 15 minutes — release, schema fingerprint, error and task-failure counts, running tasks, database size, last team sign-in, waiting and dropped events, account state — carrying no personal data; one that cannot be sent is not queued.
_Avoid_: ping, health check (the health endpoint answers one).

**Usage report**:
The daily report of what a client used: memory, storage, email volume, heavy jobs, last sign-in and last booking — the numbers the at-risk alerts and the cost-per-client figures come from.
_Avoid_: metrics, telemetry.

**Management endpoint**:
The Bearer-token endpoint of a client instance that the management app calls, one address per action, such as health, suspend or push_notification. A wrong token is refused with nothing changed.
_Avoid_: admin API, internal API.

**Webhook**:
An event a gateway or the email service sends the instance: verified by signature before anything is read, refused when its event has been seen before, stored once with its payload in the client's storage, answered quickly, and applied once by a background task; one that cannot be applied is reconciled by the five-minute task.
_Avoid_: callback, notification (a notification is for a user).

**Client storage**:
The client's own bucket in its own cloud account, holding everything cold: backups, history, archived audit rows, webhook payloads, email bodies and attachments, expense receipts, published legal documents, consent archives and exports. The instance keeps only index rows; the client takes it all when it leaves.
_Avoid_: backup (backups are one folder of it), cloud storage (alone).

**Retention**:
How long each kind of record is kept before it moves to the client's storage or is deleted — audit rows 30 days in the instance, email bodies 90 days, consent records per the legal documents, email Trash 30 days.
_Avoid_: expiry (a customer package expires; retention is the record-keeping rule), cleanup.

**Summary**:
A precomputed table the dashboards read — the day's figures, each service's performance, each practitioner's performance, each campaign's metrics — written by scheduled tasks keyed by period, so a task run twice leaves exactly one row per period; dashboards never compute on load.
_Avoid_: report (a report is what a person reads), cache.

**Notification**:
A message for one user, shown in the application's bell and feed, written by the client's own server code or pushed by the management app, sent once for each event, read or expired.
_Avoid_: alert (an at-risk alert is a management-app warning), message (an email message is a different thing), push (the push is how the platform sends one).

**Notification engine**:
The part that sends notifications — honouring each user's preferences and quiet hours, and logging every delivery attempt.
_Avoid_: notifier, push service.

**Notification preferences**:
Each user's per-channel, per-kind choices — enabled or not, and at most so many a day.
_Avoid_: settings (alone), opt-in.

**Quiet hours**:
A user's window in which notifications are held until it ends.
_Avoid_: do-not-disturb, schedule.

**Delivery log**:
The record of every notification attempt: channel, status, tries, error.
_Avoid_: email log (that is sent email's own record), audit.

**Morning briefing**:
The user's optional spoken morning summary — today's bookings, outstanding invoices, overdue tasks, new leads, flagged items — switched on or off per user (f-023).
_Avoid_: daily digest, wake-up call.

**At-risk alert**:
The warning the management app raises when a client's usage or inactivity suggests it may leave — so Mybizz can reach the client before it does.
_Avoid_: churn alert, red flag.

---

*End of `GLOSSARY`*

## Links

- **Governs:** [[[default:specifications-global/spec-nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md) (naming of common terms).
- **Topics:** documents; business.
