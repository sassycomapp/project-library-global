---
title: "adr-stripe-direct-client-account-without-connect"
updated: "2026-12-28"
doc-id: "mb-d570cc9b"
type: decision
tags: ["payments", "security"]
aliases: ["mb-d570cc9b"]
---

# Direct Client Stripe Account Without Stripe Connect

## Status
Ratified

## Context
- Every `Client` runs its own `App4` instance with its own database on Hetzner. No Stripe account, credential, configuration or transaction is shared between `Clients`.
- Stripe Connect is excluded from the Mybizz architecture. Mybizz holds no platform Stripe account and never routes or controls `Client` funds.
- Stripe's OAuth account linking and Stripe-hosted account onboarding are Stripe Connect features. Without Connect, no application can create a Stripe account for a `Client` or link one through a "Connect to Stripe" button.
- Anvil's built-in Stripe service operates through Stripe Connect on Anvil's own platform account and is not used ([[[default:adr-global/adr-stripe-official-python-library-not-anvil-stripe-service]]](C:/dev/project-library-global/adr-global/adr-stripe-official-python-library-not-anvil-stripe-service.md)).

## Decision
1. **Account ownership:**
   - The `Client` creates and owns its Stripe account directly with Stripe, in the `Client`'s own `tax_country`.
   - The `Client` completes Stripe's business verification, payout bank account and Stripe Tax head office details inside Stripe. Mybizz neither creates nor verifies the account.
2. **Credentials:**
   - The `Owner` creates a restricted API key (`rk_` prefix) in the Stripe Dashboard with exactly the permissions listed in [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md), and enters the key in the Vault ([[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md)). Full-access secret keys (`sk_` prefix) are refused.
   - The publishable key is stored in `payment_config`.
   - Test-mode and live-mode keys are separate entries and never mixed.
3. **Webhook endpoint:**
   - On first successful key entry, `App4` creates its own webhook endpoint through the Stripe API (`POST /v1/webhook_endpoints`) at that instance's own URL. The signing secret returned by Stripe is stored in the Vault.
   - No webhook endpoint is shared between instances.
4. **Status derived from Stripe, never set by hand:**
   - `App4` reads account status from the Stripe API: `charges_enabled`, `payouts_enabled`, `details_submitted`, `country`, `default_currency` and `requirements` (account), `status` and `head_office` (`GET /v1/tax/settings`), and active registrations (`GET /v1/tax/registrations`).
   - Settings shows these values as read-only status. No switch lets an `Owner` enable a capability that Stripe has not granted.
5. **Online payment availability:** Online payment is available only while all of these hold:
   - `charges_enabled` is true.
   - Stripe account `country` equals `tax_country`.
   - Stripe account `default_currency` equals `system_currency`.
   - Stripe Tax settings `status` is `active`.
6. **Disconnection:**
   - The `Owner` removes the key from the Vault and revokes the key in the Stripe Dashboard. `App4` deletes its webhook endpoint through the API while the key is still valid.
   - Online payment stops at once. Offline payment methods and all historical payment, tax and accounting records remain.

## Authoritative Citations
- *Stripe API reference — Accounts, Tax Settings, Tax Registrations, Webhook Endpoints* (status fields, settings status `active`/`pending`, registration status `active`/`scheduled`/`expired`, endpoint creation returning `secret`).
- *Stripe documentation — Connect OAuth reference* (OAuth linking requires a Connect platform `client_id`).
- *Stripe documentation — API keys* (restricted keys, per-resource Read/Write permissions, least-privilege recommendation).

## Justification
- A direct account keeps funds, liability and Stripe's contractual relationship entirely with the `Client`, matching the single-tenant model. A restricted key limits the damage of a leaked key to the permissions Mybizz needs. Deriving every status from Stripe prevents an `App4` instance from offering payment that Stripe would decline.

## Related Documents
- [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md)
- [[[default:adr-global/adr-stripe-official-python-library-not-anvil-stripe-service]]](C:/dev/project-library-global/adr-global/adr-stripe-official-python-library-not-anvil-stripe-service.md)
- [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md)
- [[[default:adr-global/adr-onboarding-vs-settings-boundary]]](C:/dev/project-library-global/adr-global/adr-onboarding-vs-settings-boundary.md)
- [[[default:adr-global/adr-dependency-based-not-multi-tenant]]](C:/dev/project-library-global/adr-global/adr-dependency-based-not-multi-tenant.md)
- [[[default:docs-platform/stripe-learnings]]](C:/dev/project-library-global/docs-platform/stripe-learnings.md)

## Links

- **Governs:** [[[default:adr-global/adr-payment-security-boundary-vault]]](C:/dev/project-library-global/adr-global/adr-payment-security-boundary-vault.md) (the key is in the Vault); [[[default:adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic]]](C:/dev/project-library-global/adr-global/adr-stripe-only-online-gateway-and-mandatory-stripe-tax-basic.md) (Stripe only); [[[default:adr-global/adr-onboarding-vs-settings-boundary]]](C:/dev/project-library-global/adr-global/adr-onboarding-vs-settings-boundary.md) (what Settings can change); [[[default:adr-global/adr-dependency-based-not-multi-tenant]]](C:/dev/project-library-global/adr-global/adr-dependency-based-not-multi-tenant.md) (nothing shared between clients).
- **Uses:** [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (connecting Stripe); [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md) (key permissions); [[[default:docs-platform/stripe-reference]]](C:/dev/project-library-global/docs-platform/stripe-reference.md) (account status and webhook calls); [[[default:anvil-docs/integrations/stripe/_index]]](C:/dev/project-library-global/anvil-docs/integrations/stripe/_index.md) (the Anvil Stripe service not used).
- **Topics:** payments; security.
