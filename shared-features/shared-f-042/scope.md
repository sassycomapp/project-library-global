---
title: "shared-f-042-scope"
updated: "2026-12-24"
doc-id: "mb-9aba54e6"
---
# shared-f-042 — Scope

## Purpose

Sends the client's goods by courier through the client's own Easyship account: delivery prices for the customer before payment, the label bought and printed from the order, and tracking that updates the order and tells the customer, so the client never sets up a courier integration (decision 10).

## Parts

- .1 Labels and tracking: the Easyship connection, shipments, labels, tracking emails and the portal
- .2 Delivery options: flat rates, weight bands, live courier rates and free delivery over a set value
- .3 Prepaid return labels (Mybizz-Ecom)

## Rules

1. The client connects its own Easyship account by pasting its API token and webhook secret into Settings; both are held in the Vault (f-002). Mybizz never opens, holds or pays for a client's courier account; Easyship charges the client.
2. Mybizz connects to Easyship only, never to individual couriers. A courier Easyship does not reach is used by hand: the team member types the carrier and tracking number.
3. A shipment is one parcel from one stock location: `preparing`, `shipped`, `delivered`, `cancelled` or `lost`. A lost parcel is sent again or refunded, as the customer prefers, with its delivery charge. Its label is bought once only, however often Buy label is pressed or retried. An order may need several; a shipment never holds more of a line than is unfulfilled.
4. Marking a shipment shipped takes the goods out of stock and releases their reservation (f-039), raises the lines' shipped quantity and completes the order when nothing is left (f-040), and emails the customer the tracking link.
5. Easyship's signed tracking webhooks move a shipment to delivered; a team member may mark it delivered; a shipment shipped 14 days without either is marked delivered automatically. Tracking that stops arriving is detected and the Owner alerted.
6. Delivery options are offered before payment: flat, weight band, live courier rate (Easyship's price plus the client's set amount) or collection (f-041), each for the countries it serves, optionally free over an order value.
7. Shipping charged to the customer is an order line taxed with Stripe's shipping tax code; its price is shown in the customer's currency (f-034).
8. A parcel to another customs territory carries the customs data Easyship needs: each product's description, HS code, country of origin and value.
9. Mybizz-Ecom may send a prepaid Easyship return label for an approved return.
10. The Owner connects Easyship; the Owner and Managers set delivery options; team members create shipments and buy labels.

## Limits

- No direct courier integrations, pick-up booking, insurance purchase, or multi-parcel label sets beyond one label per shipment. Mybizz-CS and Mybizz-FDA do not use f-042.

## Depends on

- f-002 the Vault; f-005 alerts; f-008 webhook payloads; f-009 webhook log and rate limits; f-015 sample data; f-018 email; f-001 roles; f-025 portal; f-033 tax; f-034 currencies; f-036 disputes; f-038 weights and customs data; f-039 stock; f-040 orders; f-041 collection.
