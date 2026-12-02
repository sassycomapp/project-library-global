---
title: "mybizz-accounting-system"
doc-id: "mb-692565d1"
updated: "2026-12-02"
---
# Mybizz Accounting System

## 1. Purpose and Status

Mybizz provides essential financial record keeping for each Client Instance, not a full accounting solution. This document explains the accounting rules the platform applies and the reasoning behind them. It is a platform-level explainer for application development, not a development instruction.

The binding development instructions are in [[[default:specifications-global/spec-accounting-implementation]]](C:/dev/project-library-global/specifications-global/spec-accounting-implementation.md). The binding decisions are the ten Financial ADRs in `adr-global/`. The statutory citations and justifications are in [[[default:docs-platform/statutory-justification-register]]](C:/dev/project-library-global/docs-platform/statutory-justification-register.md). The phase sequencing and scope are in [[[default:docs-platform/mybizz-financial-management-system]]](C:/dev/project-library-global/docs-platform/mybizz-financial-management-system.md). Where this document and a ratified ADR appear to differ, the ADR is the decision to follow; where the ADR no longer serves the developer's stated intent, the ADR is rewritten rather than overridden silently.

## 2. Actors and Application Topology

| Term | Meaning |
|---|---|
| `Mybizz-Live` | The company that operates the platform and sells subscriptions to Clients. |
| `Client` | A subscriber to Mybizz that operates one Client Instance. |
| `Customer` | A customer of a Client. |
| `Visitor` | An online user of a Client's service. |
| `App1` | The development environment for an individual commercial project. |
| `App2` | The Master-Template dependency that holds all executable server logic, forms and schema contracts. |
| `App3` | The cloning master that provisions Client Instances. |
| `App4` | A Client Instance: a single-tenant application with its own PostgreSQL database and no code of its own. |
| `App5` | The Mybizz-Live internal management application, which administers Mybizz subscriptions through Paddle. |

Mybizz-Live sells its subscriptions to Clients through Paddle. Clients do not sell to their Customers through Paddle. The accounting described here governs how a Client records its own trade with its own Customers; it does not govern Mybizz-Live's subscription revenue, which is outside this scope.

Each App4 runs inside the App2 dependency and uses that instance's own Stripe credentials, catalog data and database. There is no multi-tenancy: each App4 has a private database and no cross-client access.

## 3. Business Boundaries

- Supported Client jurisdictions are the United Kingdom, the European Union, the United States and Canada. Customers may be in any country served by Stripe.
- Stripe Payments and Stripe Checkout are the sole online payment gateway. PayPal and Paystack are discontinued and do not appear in any new design.
- App4 also supports manual offline settlement by `bank_transfer` and `cheque`, and commercial payment terms such as Net 30.
- Stripe Tax and Stripe Tax Complete are mandatory. App2 maintains no tax-rate table and no nexus or threshold table.
- Onboarding locks `tax_country`, `system_currency`, `rate_source` and `rate_timing` permanently. These values are derived from one another and cannot be changed after the Owner confirms them. The Owner connects a Stripe account whose `settlement_currency` equals `system_currency`, activates Stripe Tax, records existing tax registrations, and subscribes to Stripe Tax Complete.
- Onboarding displays the European Central Bank reference-rate notice to Clients in EU member states where national notification is required. Stripe Tax Complete files returns; electing ECB rates for invoicing remains the taxable entity's own statutory election.

## 4. Currency and Pricing

Currency codes follow ISO 4217 and country codes follow ISO 3166-1 alpha-2. Monetary amounts are stored as whole integers in the currency's minor unit. Server-side arithmetic uses exact fixed-point decimal, rounded half-up only when a value is persisted or a gateway payload is built. Outbound and inbound Stripe amounts follow Stripe's currency table, including zero-decimal currencies and Stripe's two-decimal scaling rule for ISK.

`system_currency` is selected once at onboarding and is immutable. It is the currency in which the Client keeps its books, reports and tax returns. The Client enters every base catalog price once in `system_currency`, excluding tax (`system_price`).

The Client selects one of three storefront display modes:

1. System currency only.
2. One nominated currency for all catalogs.
3. Customer-region currency, resolved from geolocation or a country selector, falling back to `system_currency` when the region's currency is ineligible.

Non-system prices are recalculated once every 24 hours from `system_price` using the Client's statutory exchange-rate feed plus any commercial rounding or margin the Client configures. Stripe Adaptive Pricing and checkout-time gateway currency conversion are prohibited. Stripe Checkout charges the Customer in the displayed currency and settles into `system_currency`.

UK and EU consumers see VAT-inclusive prices, computed from a daily cached Stripe Tax nominal calculation per customer country and tax code. US, Canadian, Rest-of-World and validated cross-border B2B buyers see tax-exclusive prices. The Customer's country is confirmed and locked before checkout, and a post-payment country mismatch flags the order for the Client to review before fulfilment.

## 5. Statutory Exchange Rates

Each App4 is bound at onboarding to the official rate source of its `tax_country`:

| Client jurisdiction | Rate source | Timing |
|---|---|---|
| United Kingdom | `hmrc_monthly` | `calendar_month_of_issue` |
| Canada | `boc_daily` | `issue_date_or_closest_preceding` |
| European Union | `ecb_daily` | `latest_before_issue`, except Poland which uses `previous_working_day` |
| United States | `ecb_daily` | `latest_before_issue` |

Rates are fetched once per publication cycle and stored as immutable rows. A pair with identical source and target currency returns 1. Other pairs triangulate through the source's base currency in exact decimal arithmetic. If a required rate is unpublished for the document date, document issuance is blocked with an explicit retry notice.

## 6. Accounting Lifecycle

Documents and cash are measured on two bases:

- Documents such as invoices, quotes, orders, bookings, Customer packages and unpaid expenses convert to `system_currency` at the statutory document rate on the issue or receipt date. Quotes, orders, bookings and packages are indicative only and produce no exchange gain or loss.
- Cash movements such as payments, refunds and chargebacks are recorded at the actual `system_currency` amount credited to or debited from the Client's Stripe balance transaction or bank statement.

Every advance payment immediately issues a Paid Invoice dated at receipt, locking the exchange rate, the system amount and the system tax amount. Service completion issues a Balance Invoice only when the contract total less settled payments is greater than zero.

Only draft invoices may be edited or cancelled. Issued invoices are permanently immutable and are never voided. Every refund, return, post-issue adjustment or lost chargeback issues a formal Credit Note numbered `CN-{YYYY}-{SEQ}` that references the original invoice, keeps that invoice's currency, tax rates and exchange rate, and reverses the tax in Stripe Tax.

Each service defines its cancellation policy: `free_cancel_hours`, `refund_percentage` and `no_show_forfeit_deposit`. Cancellation executes atomically through the refund service and issues the Credit Note.

Realised exchange gain or loss is computed when a cash movement reaches final settlement and is zero when the movement currency equals `system_currency`:

- Payment: settled system amount minus the invoice system amount allocated in proportion to the payment amount.
- Refund or chargeback: the original payment's system amount allocated in proportion to the refund amount, minus the refund system amount.

Immediate card and bank payments record the actual statement amount with zero exchange gain or loss. Unpaid foreign bills lock the document rate on the receipt date and recognise the realised gain or loss on settlement.

Under EU VAT Directive 2006/112/EC, Art. 91(2), certain EU member states require the taxable entity itself to notify its national tax authority before using European Central Bank reference rates for VAT conversion. App4 displays that one-time onboarding notice. Stripe Tax Complete calculates and files returns, but the choice of ECB rates for invoicing remains the Client's statutory election.

## 7. Tax, E-Invoicing and Exports

Stripe Tax performs the tax calculation, records off-Stripe and offline transactions through the unified tax transactions API, monitors thresholds, validates B2B tax identifiers and, through Stripe Tax Complete, files the returns. App2 holds no tax-rate or threshold data of its own.

For every issued invoice that carries a Stripe-Tax-validated `customer_tax_id`, App2 generates an EN 16931-compliant UBL 2.1 XML file and stores it in private R2 storage beside the PDF, including mandatory reverse-charge wording where it applies. Automated Peppol transmission is deferred to a post-MVP module.

Issued invoice PDFs and structured e-invoices are never public blobs. Retrieval is restricted to the Owner, a Manager, or the authenticated Customer who owns the record.

The platform provides in-app reports in `system_currency`: a monthly Profit and Loss statement with a dedicated Realised Exchange Gains and Losses line, aged receivables and outstanding invoices, a tax collected versus tax paid summary, and Customer statements. It provides one-click period exports for Xero, QuickBooks Online, Wave and a canonical CSV double-entry extract, carrying the invoice exchange rate and the payment actual rate.

## 8. Decision and Evidence Index

| Decision | Subject |
|---|---|
| [[[default:adr-global/adr-single-tenant-database-isolation-and-repository-hierarchy]]](C:/dev/project-library-global/adr-global/adr-single-tenant-database-isolation-and-repository-hierarchy.md) | Single-tenant database isolation and repository hierarchy |
| [[[default:adr-global/adr-strict-one-way-schema-dependency]]](C:/dev/project-library-global/adr-global/adr-strict-one-way-schema-dependency.md) | Strict one-way schema dependency |
| [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-stripe-tax-complete-delegation]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-stripe-tax-complete-delegation.md) | Stripe-only gateway and mandatory Stripe Tax |
| [[[default:adr-global/adr-immutable-system-currency-and-dynamic-storefront-currency-localization]]](C:/dev/project-library-global/adr-global/adr-immutable-system-currency-and-dynamic-storefront-currency-localization.md) | Immutable system currency and storefront localization |
| [[[default:adr-global/adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock]]](C:/dev/project-library-global/adr-global/adr-statutory-tax-inclusive-vs-tax-exclusive-storefront-pricing-and-checkout-country-lock.md) | Tax-inclusive and tax-exclusive pricing, country lock |
| [[[default:adr-global/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation]]](C:/dev/project-library-global/adr-global/adr-jurisdiction-bound-official-exchange-rate-sources-for-ledger-valuation.md) | Jurisdiction-bound exchange-rate sources |
| [[[default:adr-global/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss]]](C:/dev/project-library-global/adr-global/adr-dual-basis-foreign-currency-measurement-and-proportional-realised-fx-gain-loss.md) | Dual-basis measurement and realised FX |
| [[[default:adr-global/adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes]]](C:/dev/project-library-global/adr-global/adr-single-tax-point-invoice-trigger-post-issue-immutability-and-credit-notes.md) | Single tax point, immutability and credit notes |
| [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md) | Monetary precision and webhook idempotency |
| [[[default:adr-global/adr-structured-b2b-e-invoicing-and-canonical-accounting-exports]]](C:/dev/project-library-global/adr-global/adr-structured-b2b-e-invoicing-and-canonical-accounting-exports.md) | Structured B2B e-invoicing and exports |

The statutory basis for each decision is in [[[default:docs-platform/statutory-justification-register]]](C:/dev/project-library-global/docs-platform/statutory-justification-register.md).

## 9. Out of Scope

Mybizz-Live's own subscription revenue through Paddle is outside this system and is described in [[[default:specifications-global/spec-client-billing]]](C:/dev/project-library-global/specifications-global/spec-client-billing.md). Mybizz-FDA excludes trade and financial ledger modules. Peppol Access Point transmission is deferred. This document does not define the schema or module contracts; those are in [[[default:specifications-global/spec-accounting-implementation]]](C:/dev/project-library-global/specifications-global/spec-accounting-implementation.md).
