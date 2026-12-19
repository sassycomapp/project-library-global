---
title: "adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency"
doc-id: "mb-bf50592a"
updated: "2026-12-19"
---

# Monetary Precision, Stripe Minor-Unit Scaling and Webhook Idempotency

## Status
Ratified

## Context
- Floating-point arithmetic, unscaled zero-decimal/special-case Stripe currencies, duplicate webhook deliveries, and insecure document storage expose financial ledgers to rounding drift, double-posting, and unauthorized data access.

## Decision
1. **Precision & Stripe Currency Scaling:**
   - All stored monetary columns persist as exact whole minor-unit integers (`BIGINT`), exchange rates persist as exact published strings (`TEXT`), and all server calculations execute in `Python decimal` with half-up rounding.
   - Stripe outbound and inbound amounts follow Stripe's currency rules, including zero-decimal currencies (`JPY`, `KRW`) and `ISK` and `UGX` two-decimal scaling (`×100` outbound, `÷100` inbound).
2. **Webhook Verification, Idempotency & Event Scope:**
   - Every incoming Stripe webhook verifies cryptographic signatures prior to database writes and deduplicates by `event.id` in `webhook_log`.
   - Canonical handled events: `checkout.session.completed`, `checkout.session.async_payment_succeeded`, `checkout.session.expired`, `payment_intent.succeeded` (expanding `latest_charge.balance_transaction`), `charge.refunded`, `charge.dispute.created`, `charge.dispute.updated`, `charge.dispute.closed`, `payout.paid`, and `payout.failed`.
3. **Private Document Storage & RBAC:**
   - Issued invoice and credit-note PDFs and XMLs reside in private Cloudflare `R2` storage (`pdf_r2_key`, `einvoice_xml_r2_key`), never as public URLs or Anvil `BlobMedia` columns, and are served exclusively via server calls enforcing `Owner`, `Manager`, or owning-`Customer` authorization.

## Authoritative Citations
- *Stripe Currency & Webhook Security Specifications* (Minor-unit rules, signature verification, and idempotent event handling).
- *OWASP API Security Top 10 — API1:2023 (Broken Object Level Authorization / IDOR)*.

## Justification
- Eliminates IEEE-754 floating-point errors, prevents duplicate ledger entries on Stripe webhook retries, captures delayed payment methods cleanly, and protects confidential financial documents against unauthorized enumeration.
