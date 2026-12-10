---
title: "stripe-client-notices"
updated: "2026-12-10"
doc-id: "mb-02710cab"
---

# Stripe Client Notices

The English master text of every Stripe notice a `Client` sees in Mybizz CS and Mybizz Shop. Each notice becomes a phrase key and is translated into the five languages through the phrase files ([[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md)). Where each notice appears is set in [[[default:docs-platform/stripe-config]]](C:/dev/project-library-global/docs-platform/stripe-config.md).

| Id | Where shown | Text |
|---|---|---|
| N-01 | Settings → Payment Gateway, before a key is entered | Mybizz takes card payments through your own Stripe account. Your customers' money goes straight to your Stripe account and your bank; Mybizz never holds it and never sees card details. Create a Stripe account in your business's country, complete Stripe's checks, then create a restricted key with the permissions listed here and enter it below. |
| N-02 | Connection status | Card payments are off: Mybizz cannot use your Stripe key. Check that the key is a restricted key for this mode and that it has every permission listed here. Missing permission: {resource}. |
| N-03 | Key entry | This is a full-access key. For your security, Mybizz accepts only a restricted key. Create a restricted key in Stripe with the permissions listed here. |
| N-04 | Connection status | Card payments are off: Stripe has not yet enabled payments on your account. Stripe needs: {requirements}. Complete these in your Stripe Dashboard; Mybizz checks again automatically. |
| N-05 | Connection status | Card payments are off: your Stripe account is registered in {stripe_country}, but your business is set up in {tax_country}. Use a Stripe account in {tax_country}. |
| N-06 | Connection status | Card payments are off: your Stripe account pays out in {stripe_currency}, but your books are kept in {system_currency}. Set your Stripe account's default currency and bank account to {system_currency}. |
| N-07 | Connection status, Tax | Card payments are off: Stripe Tax is not ready. Add your head office address in Stripe Tax settings. |
| N-08 | Connection status | Card payments are off: Mybizz cannot receive messages from Stripe. Select Re-check now; if this notice stays, contact Mybizz support. |
| N-09 | Connection status, Tax | Card payments are off: you told Mybizz your business is registered for tax in {tax_country}, but Stripe Tax has no active registration there. Add your registration in Stripe Tax so the right tax is charged. |
| N-10 | Onboarding, tax question | You have said your business is not registered for tax in {tax_country}. Stripe will charge no tax on your sales until you add a tax registration in Stripe Tax. You are responsible for registering when the law requires it; Stripe warns you when your sales approach a registration threshold. |
| N-11 | After disconnect | Stripe is disconnected. Card payments are off. Your records are kept. Revoke the old key in your Stripe Dashboard. |
| N-12 | Tax, coverage warnings | Stripe Tax does not work out tax for {item_type} sold to customers in {countries}, or you have no tax registration there. Sales still go through without tax. Check with your tax adviser whether you must register or charge tax there. |
| N-13 | Tax | Stripe Tax works out and collects tax only where you are registered. It does not register you, file your returns or pay tax for you, and it is not tax advice. Stripe Tax Complete, bought in your Stripe Dashboard, adds registration and filing in some countries, partly through partners such as Taxually, which has its own terms and account. Stripe charges for these services directly; Mybizz does not. |
| N-14 | Counter screen, card reader | Card readers are not available for Stripe accounts in your country. Use the QR code or another way to pay. |
| N-15 | Settings → Payment Gateway, Live switch | You are switching to live payments. Real cards will be charged. Test records stay separate and never enter your books. |
