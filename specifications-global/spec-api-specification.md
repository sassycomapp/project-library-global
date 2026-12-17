---
title: "spec-api-specification"
doc-id: "mb-639a7203"
updated: "2026-12-17"
---
# Mybizz — API Specification (HTTP Endpoints)

**Scope:** Mybizz-wide. Covers all HTTP endpoints exposed by client instances — webhook handlers and management endpoints.

---

## 1. Endpoint Categories

Client instances expose two categories of HTTP endpoints:

| Category | Purpose | Authentication | Built In |
|---|---|---|---|
| Webhook handlers | Receive events from external services (Stripe, Amazon SES through SNS) | The sender's signature verification | Phase 2 |
| Management endpoints | mb-5-mgmt communication with client instances | Bearer token | Phase 1 |

Both ship with master_template — all client instances have them from provisioning.

---

## 2. Webhook Endpoints

### 2.1 Stripe Webhooks

**URL:** `[base_url]/_/api/webhooks/stripe`
**Method:** POST
**Authentication:** Stripe signature header (`stripe-signature`)

**Events handled** ([[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md)):
Defined in [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md), section 4.1.

**Pattern:**
1. Validate signature
2. Check idempotency (prevent duplicate processing)
3. Log to `webhook_log` table
4. Dispatch to background task
5. Return HTTP 200 immediately

### 2.2 Other Payment Gateways

None is permitted. Stripe is the only payment webhook source.

### 2.3 Amazon SES Notifications (through Amazon SNS)

**URLs:**
- `[base_url]/_/api/email/inbound` — a received email, stored by SES in the client's S3 prefix
- `[base_url]/_/api/email/events` — delivery, bounce, complaint, open and click events
- `[base_url]/_/api/email/unsubscribe` — the unsubscribe link in marketing email (signed link, no SNS)

**Method:** POST (unsubscribe: GET and POST)
**Authentication:** SNS message signature, checked with Amazon's signing certificate; the SNS subscription confirmation is accepted only for the client's own topic

**Events handled:**
- Received email → Read from S3, store in the shared inbox
- Bounce or complaint → Add the address to the suppression list
- Delivery, open, click → Update `email_log`
- Unsubscribe → Add the address to the suppression list for marketing email

**Pattern:** Same as payment webhooks — validate, log, dispatch, return 200.

### 2.4 Webhook Handler Requirements

| Requirement | Rule |
|---|---|
| Response time | Must return HTTP 200 within 5 seconds |
| Signature validation | Reject invalid signatures with HTTP 400 |
| Idempotency | Check `webhook_log` before processing to prevent duplicates |
| Logging | Every webhook with a valid signature is logged to the `webhook_log` table. A webhook with an invalid signature gets HTTP 400, no `webhook_log` row and an `error_log` entry |
| Processing | Deferred to background task — never process in HTTP handler |
| Error handling | Log failures to `webhook_log.error_message` |
| Reconciliation | A background task every 5 minutes retries orphaned (unprocessed) webhook rows |

---

## 3. Management Endpoints

The management endpoint `/_/api/management/{action}`, its authentication and its actions are designed in [[[default:shared-features/shared-f-012/specification]]](C:/dev/project-library-global/shared-features/shared-f-012/specification.md) section 1.1.

---

## 4. Server Function Pattern

Server functions return the data itself and raise an exception on failure; the global client-side error handler shows the error plainly. HTTP endpoints return HTTP status codes, with a short JSON error body on failure (section 6).

See [[[default:specifications-global/spec-anvil-platform-standards|Anvil Platform Standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) §2.

---

## 5. Rate Limiting

HTTP endpoints are subject to the same rate limits as all server functions: the limits of [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) section 3, counted in the `rate_limits` table (f-009).

---

## 6. Error Responses

All HTTP endpoints return standard error responses:

| HTTP Status | Meaning |
|---|---|
| 200 | Success |
| 400 | Invalid request (bad signature, malformed payload) |
| 403 | Authentication failed (invalid Bearer token) |
| 500 | Server error (logged to `error_log`) |

