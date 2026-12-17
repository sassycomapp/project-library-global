---
title: "spec-integration"
doc-id: "mb-a1d9a710"
updated: "2026-12-17"
---
# Mybizz — Integration Specification

**Scope:** Mybizz-wide. Covers all external service integrations — Amazon SES (all email), Stripe (card payments).

---

## 1. Integration Architecture

All external service integrations follow the same pattern:

1. **Credentials stored in Vault** — secret keys encrypted at rest, never in config tables
2. **Server-side only** — integration code lives in server modules, never client code
3. **Response envelope** — all integration calls return `{'success': bool, 'data': ...}` or `{'success': bool, 'error': ...}`
4. **Error logging** — all integration failures logged to `error_log` table
5. **Retry logic** — exponential backoff for transient failures

---

## 2. Amazon SES Integration

Amazon SES is the single email service: every email received and sent. The CRM is built into the application; no outside CRM is integrated ([[[default:adr-global/adr-amazon-ses-email-and-crm|Amazon SES for Email; CRM Built In]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md)).

### 2.1 Credentials

| Vault Key | Purpose | Used By |
|---|---|---|
| `aws_access_key_id`, `aws_secret_access_key` | SES API and the client's received-email prefix in S3, scoped to this client | Sending, receiving |
| `ses_smtp_password` | Anvil's Custom Mail Server | System email |

All three are written by mb-5-mgmt at provisioning. Each client has its own SES tenant and domain identity in Mybizz's AWS account, region `eu-west-1`.

### 2.2 Sending

**SMTP constants (identical for all clients, not stored):**
- Host: `email-smtp.eu-west-1.amazonaws.com`
- Port: `587` (STARTTLS)

**Client-specific configuration (in `email_config` table):**
- `from_email` — an address on the client's domain
- `from_name` — sender display name

**Emails sent through the SES API:**
- Booking confirmations
- Appointment reminders (24h and 1h)
- Invoice delivery
- Payment receipts
- Welcome emails (post-onboarding)
- Marketing sequences and broadcasts

**Error handling:**
- Connection failures → retry 3 times with exponential backoff
- Authentication failures → log to `error_log`, alert owner
- Throttling → queue and retry on next scheduled run

### 2.3 Receiving

MX record on the client's domain → SES → the client's S3 prefix → SNS → `[base_url]/_/api/email/inbound` → a background task reads the email from S3, stores it in the instance and deletes it from S3. An S3 lifecycle rule deletes any received email file 7 days after it arrives, so no file stays in S3 if its processing fails.

### 2.4 Events and Unsubscribe

- SES reports deliveries, bounces, complaints, opens and clicks through SNS to `[base_url]/_/api/email/events`.
- A hard bounce or a complaint adds the address to the suppression list; no email is sent to a suppressed address.
- Every marketing email carries an unsubscribe link to `[base_url]/_/api/email/unsubscribe` and the `List-Unsubscribe` and `List-Unsubscribe-Post` headers.

### 2.5 Marketing Email

**Campaign types:**
- **Sequences** — automated email sequences triggered by events (new client welcome, appointment follow-up, re-engagement, referral request)
- **Broadcasts** — one-time email announcements sent to selected segments

**Integration pattern:**
1. The application's campaign tables hold the campaign and its enrolled contacts
2. An hourly background task sends the next email of each enrolment through SES
3. Opens and clicks arrive as SES events (2.4)
4. Unsubscribes are handled automatically (2.4)

**Error handling:**
- Throttling → skip contact, retry on next hourly run
- API errors → log to `error_log`, continue with next contact
- Maximum 3 retries per contact per campaign run

### 2.6 Volume and Reputation Limits

Each client's sending is limited so that one client cannot harm the shared SES account ([[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md)):

| Limit | Warning | Hard limit | At the hard limit |
|---|---|---|---|
| Marketing email | 20,000 a month | 25,000 a month | Marketing sends pause until the next month; booking, invoice and sign-in emails continue |
| All email | 40,000 a month | 50,000 a month | All sending except sign-in email pauses until the next month; the developer is notified |

- **Tenant reputation policy:** each client's SES tenant carries SES's standard reputation policy. When that client's bounce or complaint rate reaches the policy's pause level, SES pauses that client's sending alone. Mgmt notifies the client and the developer.
- **Account alarms:** two AWS CloudWatch alarms on Mybizz's SES account warn the developer at a 4% bounce rate and a 0.08% complaint rate, below Amazon's review levels of 5% and 0.1%.

### 2.7 DNS Records

Written on the client's domain at onboarding: MX `inbound-smtp.eu-west-1.amazonaws.com`; the three DKIM CNAME records; MAIL FROM `mail.{domain}` with MX `feedback-smtp.eu-west-1.amazonses.com`; SPF `v=spf1 include:amazonses.com ~all`; DMARC `v=DMARC1; p=quarantine; adkim=r; aspf=r`.

---

## 3. Stripe Integration

### 3.1 Credentials

Vault entries, `payment_config` columns and restricted-key permissions are defined in [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md), sections 3.1 to 3.3.

### 3.2 Payment Processing

**Flow:**
1. The customer's country is confirmed and locked ([[[default:adr-global/adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock]]](C:/dev/project-library-global/adr-global/adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock.md))
2. Server creates a Stripe Checkout session: amount read from the database, localised `unit_amount`, `currency`, `tax_code`, `tax_behavior` (`inclusive` for UK and EU consumers, `exclusive` for all others), `automatic_tax` enabled
3. Customer pays on Stripe Checkout
4. Stripe sends webhook to `/_/api/webhooks/stripe`
5. Webhook handler verifies the signature, deduplicates by `event.id` and dispatches to a background task
6. Background task records the payment, issues a Paid Invoice dated at payment receipt (Stripe Checkout records the tax)

A Balance Invoice is issued at service completion only when `contract_total − settled_payments > 0` ([[[default:adr-global/adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes]]](C:/dev/project-library-global/adr-global/adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes.md)).

**Test mode:** `payment_config.test_mode` flag. Test and live restricted keys are separate Vault entries, distinguished by prefix (`rk_test_` and `rk_live_`) ([[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md), section 3.1). Counter sales and invoices paid later follow [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md), sections 3.4 to 3.6.

### 3.3 Webhook Events

Events and their actions are defined in [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md), section 4.1.

**Webhook URL:** `[base_url]/_/api/webhooks/stripe`
**Signature verification:** required on every webhook before any database write ([[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md)).

### 3.4 Error Handling

| Error | Action |
|---|---|
| Card declined | Show error to customer, allow retry |
| API timeout | Retry once, then fail booking gracefully |
| Invalid API key | Log to `error_log`, alert owner via notification |
| Webhook signature failure | Return HTTP 400, log to `webhook_log` |

---

## 4. Stripe Only

Stripe is the sole online payment gateway. No other online gateway is permitted ([[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md)).

---

## 5. Payment Service Layer

Every online payment goes through one service interface to Stripe.

**Service interface:**
```python
def create_payment(amount, currency, description, metadata) -> dict
def verify_payment(payment_id) -> dict
def refund_payment(payment_id, amount=None) -> dict
```

**Currency:** the customer pays in the displayed currency, set by the storefront display mode: system currency, one nominated currency, or the currency of the customer's region. Stripe converts to the system currency at capture. Stripe Adaptive Pricing is not used. Refunds are paid in the currency of the payment ([[[default:shared-features/shared-f-034/decisions/adr-immutable-system-currency-and-dynamic-storefront-currency-localization]]](C:/dev/project-library-global/shared-features/shared-f-034/decisions/adr-immutable-system-currency-and-dynamic-storefront-currency-localization.md)).

**Offline payments:** the Owner or a Manager records a `bank_transfer` or `cash` payment with its date, reference and the system-currency amount received. Every sale is recorded in Stripe Tax exactly once: Stripe Checkout with automatic tax records an online sale and its Stripe refunds by itself; an invoice issued before payment is recorded by the application at issue (`POST /v1/tax/transactions/create_from_calculation`), and any Checkout session that pays it has automatic tax off; a credit note against an application-recorded sale is reversed with `POST /v1/tax/transactions/create_reversal`.

**Accounting:** every payment, refund and chargeback is one row in the payments table. Each row holds `kind`, `method`, `status`, `amount` and `currency`, `system_amount` (the actual amount from Stripe's balance transaction or the bank), `actual_rate`, `fee` and `realised_fx_gain_loss`. The fee is shown as an expense, and realised exchange gains and losses on their own profit and loss line ([[[default:shared-features/shared-f-035/decisions/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss]]](C:/dev/project-library-global/shared-features/shared-f-035/decisions/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss.md)).

**Language:** Stripe Checkout is given the app language as `locale`.

---

## 6. Secret Management

All integration secrets follow the two-level model defined in [[[default:shared-features/shared-f-002/specification|Vault System Specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md):
1. **Anvil Secrets** holds exactly one item: `encryption_key`
2. **Vault** holds all integration credentials (Amazon SES, Stripe, R2)
3. **`payment_config`** holds only publishable keys (safe for client-side)
4. **`email_config`** holds only sender name and email (not credentials)

**Enforcement:** Any server function that saves payment config must assert that secret key columns are not present. See [[[default:shared-features/shared-f-002/specification|Vault System Specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) §2.

---

## 7. Integration Error Logging

All integration failures are logged to the `error_log` table with:

- `function_name` — the integration function that failed
- `error_type` — exception class
- `error_message` — error details
- `severity` — "error" for transient failures, "critical" for configuration failures

---

## 8. Three-Tier Email Architecture

Email communications are deliberately classified into three distinct tiers, each using a
separate stream appropriate to its purpose:

| Tier | Purpose | Mechanism | Examples | Sender identity |
|---|---|---|---|---|
| 1 — System | Sign-in and account email | Anvil's Users service through SES (Custom Mail Server) | Login confirmations, password resets, email verification | Client's business domain (noreply) |
| 2 — Transactional | Business-operational, client's identity | SES API, transactional stream | Booking confirmations, reminders, invoices, payment receipts | Client's business domain |
| 3 — Marketing | Campaign sequences, newsletters | SES API, marketing stream | Broadcast emails, automated sequences, newsletters | Client's business domain |

**Tier 3 additional requirements:**
- Unsubscribe management per contact
- Open and click tracking
- Campaign performance reporting
- Separation from transactional stream (marketing failures do not block transactional delivery)

This tier model ensures transactional delivery reliability is never compromised by marketing
volume or reputation issues.

---

## 9. Client Domain Protection

Each client's website record is proxied through Cloudflare, in the client's own Cloudflare account, with Cloudflare's free web application firewall managed rules, DDoS protection and bot blocking switched on. Mgmt writes the record through the Cloudflare API at onboarding ([[[default:specifications-global/spec-client-activation-runbook|Client Instance Activation Runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md) Step 10). The email records (2.7) stay unproxied, because mail cannot pass through Cloudflare's proxy. Cached public pages also lower the container's data transfer.

---

## 10. Mybizz's Own Integrations

These serve Mybizz-Live Ltd, not client instances, and are used by Mgmt only:

| Service | Use | Decision |
|---|---|---|
| Paddle | Client subscriptions and billing | [[[default:shared-features/shared-f-013/specification\|Client Billing]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md) |
| FreeAgent | Read-only: tax and accounts deadlines, Corporation Tax returns, the Wise bank feed check, monthly income and costs | [[[mb-5-mgmt-project-library:adr-local/adr-freeagent-integration]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/adr-local/adr-freeagent-integration.md) |
| Hetzner Cloud | Application servers: provisioning, releases, resizing and checks, through the provisioning runner | [[[default:specifications-global/spec-client-instance-hosting\ |
| Ubicloud | Managed PostgreSQL: client databases and the size stage | [[[default:specifications-global/spec-client-instance-hosting\ |
| Groq | AI writing and speech-to-text for every client, with an organisation spend limit of £1,700 a month and alerts at 50%, 75% and 90% | [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) |
| Amazon Polly | Every spoken answer, in the language of the client's application (decision 21) | [[[default:project-suite-scope/mybizz-suite-design]]](C:/dev/project-library-global/project-suite-scope/mybizz-suite-design.md) |

