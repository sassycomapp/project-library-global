---
title: "shared-f-047-research"
updated: "2026-12-28"
doc-id: "mb-e32797fb"
type: feature
tags: ["messages", "outside services"]
aliases: ["mb-e32797fb"]
---
# Mybizz SMS Provider Research

What the public documentation of SMSGate states about the points that [[[default:shared-features/shared-f-047/scope]]](C:/dev/project-library-global/shared-features/shared-f-047/scope.md) and [[[default:shared-features/shared-f-047/specification]]](C:/dev/project-library-global/shared-features/shared-f-047/specification.md) rely on. Research date: 2026-12-24.

## 1. Points and findings

| Point | What the public documentation states | Source | Settled |
|---|---|---|---|
| Cloud API | Base `https://api.sms-gate.app/3rdparty/v1`. `GET /devices` returns each device's id and `lastSeen`. `POST /messages` takes `textMessage.text`, `phoneNumbers`, `deviceId` and `isEncrypted`. Sign-in by username and password works and is labelled legacy; tokens (JWT) are recommended | https://docs.sms-gate.app/integration/api/ ; https://github.com/android-sms-gateway/client-go/tree/master/smsgateway | Yes |
| Encrypted send | With `isEncrypted` `true`, the message text and every phone number are encrypted | https://docs.sms-gate.app/privacy/encryption/ | Yes |
| Webhooks | Each registration is for one event; `sms:received`, `sms:sent`, `sms:delivered`, `sms:failed` and `system:ping` exist | https://docs.sms-gate.app/features/webhooks/ | Yes |
| Incoming text | The phone sends the `sms:received` webhook straight to the registered address with the text in plain form, the sender in `sender`; end-to-end encryption covers messages passing through the cloud server | https://docs.sms-gate.app/privacy/encryption/ ; https://raw.githubusercontent.com/capcom6/android-sms-gateway/master/app/src/main/java/me/capcom/smsgateway/modules/receiver/ReceiverService.kt ; https://raw.githubusercontent.com/capcom6/android-sms-gateway/master/app/src/main/java/me/capcom/smsgateway/modules/webhooks/WebHooksService.kt | Yes |
| Signature and retries | `X-Signature` is the HMAC-SHA256 of the body and `X-Timestamp`, with the signing key from the app's Settings → Webhooks. Each attempt has a fresh timestamp; 14 retries span about 2 days | https://raw.githubusercontent.com/capcom6/android-sms-gateway/master/app/src/main/java/me/capcom/smsgateway/modules/webhooks/plugins/PayloadSingingPlugin.kt ; https://raw.githubusercontent.com/capcom6/android-sms-gateway/master/app/src/main/java/me/capcom/smsgateway/modules/webhooks/workers/WebhookQueueProcessorWorker.kt | Yes |
| Ping | `system:ping` is off until an interval is set in the app's Settings → Ping | https://docs.sms-gate.app/features/ping/ ; https://raw.githubusercontent.com/capcom6/android-sms-gateway/master/app/src/main/java/me/capcom/smsgateway/modules/ping/PingSettings.kt | Yes |
| Installing the app | Android 6.0 or later. The APK is downloaded from GitHub; no Google Play listing is found, and Play Protect warns of or blocks the install | https://docs.sms-gate.app/installation/ ; https://github.com/capcom6/android-sms-gateway/blob/master/app/build.gradle | Yes |
| Cost and terms of the cloud server | Free, with no service level stated; new cloud features may carry a cost. An inactive device and its messages are deleted after 1 year | https://docs.sms-gate.app/pricing/ ; https://docs.sms-gate.app/privacy/policy/ | Yes |

## 2. Design consequences

- The instance registers five webhooks, one for each event (specification 1.1 step 3).
- An incoming text arrives in plain form over HTTPS from the phone and is not decrypted; the cloud server never carries it (specification 1.2 step 2).
- The setup steps set a ping interval (specification 1.1 step 1).
- The notice before connecting says that the app is downloaded from outside Google Play and that Android warns (scope rule 7).

## 3. To confirm in the SMSGate account

1. Each of the five events reaches a test instance with a valid signature.
2. The install on a current Android phone, and the battery settings that keep the app running.

## Links

- **Topics:** messages; outside services.
