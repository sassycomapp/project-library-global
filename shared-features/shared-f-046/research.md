---
title: "shared-f-046-research"
updated: "2026-12-28"
doc-id: "mb-5bafa6d1"
type: feature
tags: ["messages", "outside services"]
aliases: ["mb-5bafa6d1"]
---
# Mybizz WhatsApp Provider Research

What the public documentation of Meta WhatsApp and Groq states about the points that [[[default:shared-features/shared-f-046/scope]]](C:/dev/project-library-global/shared-features/shared-f-046/scope.md) and [[[default:shared-features/shared-f-046/specification]]](C:/dev/project-library-global/shared-features/shared-f-046/specification.md) rely on. Research date: 2026-12-24.

## 1. Points and findings

| Point | What the public documentation states | Source | Settled |
|---|---|---|---|
| Charges | Meta charges per message. From 1 October 2026 service replies are charged after the first 1,000 a number sends in a month. Messages in a free entry point window are free. Meta's rate page states no charge for utility messages sent in response to users. Without a payment method on the account, delivery stops beyond the free allowance | https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing ; https://developers.facebook.com/docs/whatsapp/updates-to-pricing ; https://whatsappbusiness.com/products/platform-pricing/ | Yes: templates are sent only outside the window |
| Embedded Signup | The page that opens it is on a domain listed in Mybizz's app (Allowed domains and OAuth redirect addresses, HTTPS). Version 4 applies; versions 2 and 3 end on 15 October 2026. A provider onboards 10 new business accounts in 7 days, 200 after business verification, app review and access verification | https://developers.facebook.com/docs/whatsapp/embedded-signup/implementation ; https://developers.facebook.com/docs/whatsapp/solution-providers/get-started-for-tech-providers | Yes |
| Coexistence | Offered in the EEA, the EU and the UK, with WhatsApp Business app 2.24.17 or later; 20 messages a second; the number is not registered again; phone messages arrive as `smb_message_echoes`; it disconnects after about 14 days without the phone. Within 24 hours the provider calls `smb_app_data` for `smb_app_state_sync` and for `history`, or the business must be offboarded. The business may refuse to share history | https://developers.facebook.com/docs/whatsapp/embedded-signup/custom-flows/onboarding-business-app-users ; https://developers.facebook.com/documentation/business-messaging/whatsapp/changelog | Yes |
| Sending and media | Free-form messages within 24 hours of the customer's last message; text up to 4,096 characters; images up to 5 MB and documents up to 100 MB; a media address lasts 5 minutes | https://developers.facebook.com/docs/whatsapp/cloud-api/guides/send-messages ; https://developers.facebook.com/docs/whatsapp/cloud-api/reference/media | Yes |
| Webhooks | Signed in `X-Hub-Signature-256`; failed deliveries are retried for 36 hours | https://developers.facebook.com/docs/graph-api/webhooks/getting-started | Yes |
| Utility templates | They answer a customer's request or transaction and are not promotional; Meta can move a template to marketing, and an enquiry follow-up is at risk of that | https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-categorization | Yes |
| Opt-in | The business needs "opt-in permission from the recipient confirming that they wish to receive subsequent messages". Whether a customer who writes first and is told of follow-ups has given it is not stated | https://whatsappbusiness.com/policy/ | Yes: the design asks for a YES |
| AI on WhatsApp | General-purpose AI assistants are barred; a business's own assistant about its business is not | https://www.facebook.com/legal/Meta-Terms-for-WhatsApp-Business-Platform | Yes |
| Messaging limit | A new business portfolio reaches 250 customers in 24 hours outside service windows, 2,000 after verification | https://developers.facebook.com/docs/whatsapp/messaging-limits | Yes |
| Whisper models | `whisper-large-v3` and `whisper-large-v3-turbo` are production models | https://console.groq.com/docs/models | Yes |
| Audio accepted | flac, mp3, mp4, mpeg, mpga, m4a, ogg, wav and webm; 25 MB on the free tier, 100 MB on the developer tier; each request is billed as at least 10 seconds | https://console.groq.com/docs/speech-to-text | Yes |
| Data kept | Audio is not retained by default; logs for troubleshooting or abuse are kept up to 30 days. Every customer may switch on Zero Data Retention in Data Controls. Data is processed in the United States | https://console.groq.com/docs/your-data | Yes |

## 2. Design consequences

- Embedded Signup runs on Mybizz's connect page at `mgmt.mybizz.live`, because each client's address cannot be listed in Mybizz's app (specification 1.1).
- On the coexistence path Mgmt asks for the two synchronisations within 24 hours; nothing of what Meta then sends is kept (specification 1.1 step 3).
- A template is used only while it is approved and still `utility` (specification 1.4 step 2).
- The client adds a payment method to its WhatsApp Business account (specification 1.1 step 4).
- A follow-up or reminder template goes only after the customer answers YES (scope rule 6).
- A WhatsApp voice note (ogg) is within Groq's formats.

## 3. To confirm in a Meta test account

1. Embedded Signup from the connect page, on the ordinary and the coexistence path.
2. The category Meta gives each of the four templates.

## Links

- **Topics:** messages; outside services.
