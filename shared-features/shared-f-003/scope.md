---
title: "shared-f-003-scope"
updated: "2026-12-28"
doc-id: "mb-a8146b8c"
type: feature
tags: ["screens", "payments", "hosting", "access and roles"]
aliases: ["mb-a8146b8c"]
---
# shared-f-003 — Scope

## Purpose

f-003 takes a business from its first visit to a working instance without help: it registers and pays, Mgmt builds its instance, and a guided wizard sets the instance up in a natural order, with a help video on every step. This is how Mybizz is virtually plug-and-play.

## Parts

- **f-003.1 Self-registration with the client reference number:** the registration page, the email check, the Cloudflare guide and the hand-over to payment and provisioning.
- **f-003.2 Guided setup wizard:** the wizard itself, its order of steps for each product, saving and resuming, and going live.
- **f-003.3 Setup wizard steps for brand palette, domain and payment gateway:** the three steps used by the platform applications.

## Rules

### Registration (f-003.1)

1. A business registers on Mybizz's registration page, which Mgmt serves, for one product. The page asks for the business name, trade (not for `mb-1-fda`), country, the Owner's full name and email, the client's domain (not for `mb-1-fda`), the instance name and the language.
2. Registration accepts only a country in Mybizz's markets (f-013) and an instance name of 3 to 30 lowercase letters, digits and hyphens not already in use.
3. The Owner's email is confirmed by a link valid for 24 hours before the registration goes on.
4. The page then guides the client, with a short video, through opening the client's own free Cloudflare account, switching R2 on, adding the client's domain to Cloudflare DNS (not for `mb-1-fda`), and inviting Mybizz's Cloudflare user. The registration goes on only when Mgmt sees the invitation.
5. The client then chooses its plan, and assisted setup where the product sells it, and pays in Paddle's checkout (f-013). Mgmt issues the client reference number (`mb-5-mgmt` f-070) and runs New client (`mb-5-mgmt` f-071) only after the first payment.
6. A registration not paid within 7 days is deleted with everything it holds.

### The wizard (f-003.2)

7. The Owner's first sign-in opens the wizard. Only an Owner uses it.
8. The wizard runs the steps of its product, in the order of the step table in `specification.md`. Each step belongs to the feature named beside it, which holds the step's data and its check.
9. A step is done when its feature's check passes, or skipped where the table allows a skip. Each step saves when it is done; an Owner who leaves returns to the first step not done.
10. Every step has a help video and a tooltip (f-006). The wizard shows its progress throughout and allows going back to any earlier step.
11. A step that sets a Settings value opens that Settings tab, which shows "Return to setup" until the wizard is complete.
12. Values that are fixed once confirmed (f-034's tax country and currency, f-026's acknowledgement) are confirmed in their step and never changed afterwards.
13. The wizard is complete when every required step of the product is done. Then the instance goes live: its public pages, channels, bookings and orders open to the public. Before that, the public sees a holding page and only the Owner's own tests reach a channel.
14. Completion and every fixed confirmation are pushed to Mgmt as events (f-012), and Mgmt records them in its amendment log (`mb-5-mgmt` f-070).
15. Assisted setup is Mybizz taking the Owner through the wizard on a call. The Owner operates the instance throughout; Mybizz never signs in to it (f-001). Mybizz-FDA sells no assisted setup.

### Palette, domain and payment gateway (f-003.3)

16. The palette step offers the brand palettes of f-010 with a live preview; keeping `professional_blue` counts as a choice.
17. The domain step opens with the client's choice of email mode (decision 16): forwarding, which keeps the client's existing mailbox (f-018.1), or domain mailboxes (f-018.3). Mgmt writes the records of that mode in the client's Cloudflare DNS, and the step checks them until every record is live. SPF is written on the MAIL FROM domain `mail.{domain}` only, never on the root domain, and DMARC is written only where the domain has none, so the client's own mail keeps working. Forwarding leaves MX untouched and shows the unique inbound address to forward enquiries to. Domain mailboxes move MX to Amazon SES; where the domain already receives email elsewhere, the Owner confirms first that all of the domain's email moves into the Team Inbox.
18. The payment gateway step connects the client's Stripe account (f-032) in test or live mode. f-032's check also requires the account's settlement currency to equal the system currency and Stripe Tax to be on ([[[default:adr-global/adr-onboarding-vs-settings-boundary]]](C:/dev/project-library-global/adr-global/adr-onboarding-vs-settings-boundary.md)).

### Opening registration (f-003.1)

19. Each product's registration is `closed`, `rehearsal` or `open`, and is `closed` until the Mgmt Owner changes it. Only the Mgmt Owner changes it, with a fresh second factor, and every change is audited. No release, task or other feature ever changes it: a released product may be sold, but only an `open` one can be registered for.
20. While registration is `closed`, no registration starts and none under way goes on. The page says that registration is not open, and asks for nothing. A payment Paddle has already taken is always honoured.
21. In `rehearsal`, one registration can be made through a private link that the Mgmt Owner makes. The link is long and random, works once, ends after 24 hours, and stops when another is made or the state changes. Anyone else sees the page of a closed product.
22. Registration leaves `closed` only when the product has a completed release (`mb-5-mgmt` f-072).
23. No product is open while Paddle is in sandbox: `open` is refused, and a product left `open` answers as `closed` until Paddle is live. `rehearsal` works in both.

## Limits

- The website record of the client's domain is written by Mgmt at New client, so the instance is reached at the client's own domain from the first sign-in (`mb-5-mgmt` f-071).
- Each step's own fields, texts and checks belong to the feature named in the step table, not to f-003.
- Changing the email mode after setup is done in Settings, by f-018.
- The Owner's account, password and second factor are f-001.
- A test client and Mybizz's own client do not register: the Mgmt Owner makes them (`mb-5-mgmt` f-070).
- In a demo app the setup wizard is read-only (f-014 rule 7).

## Depends on

- f-001: the Owner account and the welcome email.
- f-006: help videos, tooltips and the app language.
- f-012: events to Mgmt.
- f-013: the markets, plans and Paddle checkout.
- Every feature named in the step table.
- `mb-5-mgmt` f-070, f-071, f-072 and f-080: the reference number, the amendment log, New client, the client's zone and DNS records, the completed release, and the audit record.

## Links

- **Governs:** [[[default:adr-global/adr-onboarding-vs-settings-boundary]]](C:/dev/project-library-global/adr-global/adr-onboarding-vs-settings-boundary.md) (what setup fixes and what Settings changes); [[[default:adr-global/adr-onboarding-finality]]](C:/dev/project-library-global/adr-global/adr-onboarding-finality.md) (confirmations that are never changed).
- **Uses:** [[[default:shared-features/shared-f-014/scope]]](C:/dev/project-library-global/shared-features/shared-f-014/scope.md) (read-only wizard in demos); [[[default:shared-features/shared-f-001/scope]]](C:/dev/project-library-global/shared-features/shared-f-001/scope.md) (the Owner account and welcome email); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md) (help videos, tooltips and app language); [[[default:shared-features/shared-f-012/scope]]](C:/dev/project-library-global/shared-features/shared-f-012/scope.md) (events to Mgmt); [[[default:shared-features/shared-f-013/scope]]](C:/dev/project-library-global/shared-features/shared-f-013/scope.md) (markets, plans and Paddle checkout); [[[default:shared-features/shared-f-034/scope]]](C:/dev/project-library-global/shared-features/shared-f-034/scope.md); [[[default:shared-features/shared-f-026/scope]]](C:/dev/project-library-global/shared-features/shared-f-026/scope.md); [[[default:shared-features/shared-f-010/scope]]](C:/dev/project-library-global/shared-features/shared-f-010/scope.md); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md).
- **Tested by:** [[[default:shared-features/shared-f-003/tests]]](C:/dev/project-library-global/shared-features/shared-f-003/tests.md).
- **Topics:** screens; payments; hosting; access and roles.
