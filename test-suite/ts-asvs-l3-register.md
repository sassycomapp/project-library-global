---
title: "ts-asvs-l3-register"
updated: "2026-12-28"
doc-id: "mb-2df33fd9"
type: test
tags: ["testing", "security"]
aliases: ["mb-2df33fd9"]
---
# Test Suite — ASVS 5.0 Level 3 Register

Every ASVS 5.0 Level 3 requirement, its standing and where it applies. The security target is in [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 1; test SC-19 proves this register. The wording of each requirement is in [ASVS 5.0](https://github.com/OWASP/ASVS/tree/v5.0.0/5.0/en).

| Standing | Meaning |
|---|---|
| Met | Built, set or documented, and proven by SC-19 |
| Prove | Promised only once a test proves it; until then it counts as an exception |
| Exception | Not fully met; the note says what is done instead |
| Not applicable | The thing the requirement protects does not exist |

Where an app is hosted on anvil.works, the web server and browser settings are Anvil's: requirements 3.4.7, 3.4.8, 3.5.8, 3.7.4, 4.1.4, 12.1.5, 13.4.6, 13.4.7 are met there only as far as Anvil's own settings meet them.

| ASVS | Area | Standing | Applies to | Note |
|---|---|---|---|---|
| 1.2.10 | Injection Prevention | Met | Every path | — |
| 1.3.12 | Sanitization | Met | Every path | — |
| 1.5.3 | Safe Deserialization | Met | Every path | — |
| 2.3.5 | Business Logic Security | Exception | Every path | Fresh second factor, audit row and email notice |
| 2.4.2 | Anti-automation | Met | Every path | — |
| 3.1.1 | Web Frontend Security Documentation | Met | Every path | — |
| 3.2.3 | Unintended Content Interpretation | Prove | Every path | — |
| 3.3.5 | Cookie Setup | Met | Every path | — |
| 3.4.7 | Browser Security Mechanism Headers | Met | Every path | — |
| 3.4.8 | Browser Security Mechanism Headers | Met | Every path | — |
| 3.5.6 | Browser Origin Separation | Met | Every path | — |
| 3.5.7 | Browser Origin Separation | Met | Every path | — |
| 3.5.8 | Browser Origin Separation | Met | Every path | — |
| 3.6.1 | External Resource Integrity | Prove | Every path | — |
| 3.7.3 | Other Browser Security Considerations | Met | Every path | — |
| 3.7.4 | Other Browser Security Considerations | Prove | Every path | — |
| 3.7.5 | Other Browser Security Considerations | Met | Every path | — |
| 4.1.4 | Generic Web Service Security | Met | Every path | — |
| 4.1.5 | Generic Web Service Security | Met | Every path | — |
| 4.2.2 | HTTP Message Structure Validation | Met | Every path | — |
| 4.2.3 | HTTP Message Structure Validation | Met | Every path | — |
| 4.2.4 | HTTP Message Structure Validation | Met | Every path | — |
| 4.2.5 | HTTP Message Structure Validation | Met | Every path | — |
| 5.2.4 | File Upload and Content | Met | Every path | — |
| 5.2.5 | File Upload and Content | Met | Every path | — |
| 5.2.6 | File Upload and Content | Met | Every path | — |
| 5.3.3 | File Storage | Met | Every path | — |
| 6.3.5 | General Authentication Security | Met | Every path | — |
| 6.3.6 | General Authentication Security | Exception | Every path | Email reset of a lost second factor stays until a test proves a safe replacement |
| 6.3.7 | General Authentication Security | Met | Every path | — |
| 6.3.8 | General Authentication Security | Prove | Every path | — |
| 6.4.5 | Authentication Factor Lifecycle and Recovery | Not applicable | — | Nothing expires |
| 6.4.6 | Authentication Factor Lifecycle and Recovery | Met | Every path | — |
| 6.5.6 | General Multi-factor authentication requirements | Met | Every path | — |
| 6.5.7 | General Multi-factor authentication requirements | Met | Every path | — |
| 6.5.8 | General Multi-factor authentication requirements | Met | Every path | — |
| 6.6.4 | Out-of-Band authentication mechanisms | Not applicable | — | No push sign-in |
| 6.7.1 | Cryptographic authentication mechanism | Prove | Every path | — |
| 6.7.2 | Cryptographic authentication mechanism | Prove | Every path | — |
| 7.5.3 | Defenses Against Session Abuse | Met | Every path | — |
| 8.1.3 | Authorization Documentation | Met | Payment, administration, financial-record and high-value paths | — |
| 8.1.4 | Authorization Documentation | Met | Payment, administration, financial-record and high-value paths | — |
| 8.2.4 | General Authorization Design | Met | Payment, administration, financial-record and high-value paths | — |
| 8.3.2 | Operation Level Authorization | Met | Every path | — |
| 8.3.3 | Operation Level Authorization | Met | Every path | — |
| 8.4.2 | Other Authorization Considerations | Exception | Every path | Security key, fresh second factor and audit row |
| 10.2.3 | OAuth Client | Met | Every path | — |
| 10.3.5 | OAuth Resource Server | Not applicable | — | Mybizz runs no authorisation server |
| 10.4.12 | OAuth Authorization Server | Not applicable | — | Mybizz runs no authorisation server |
| 10.4.13 | OAuth Authorization Server | Not applicable | — | Mybizz runs no authorisation server |
| 10.4.14 | OAuth Authorization Server | Not applicable | — | Mybizz runs no authorisation server |
| 10.4.15 | OAuth Authorization Server | Not applicable | — | Mybizz runs no authorisation server |
| 10.4.16 | OAuth Authorization Server | Not applicable | — | Mybizz runs no authorisation server |
| 11.1.3 | Cryptographic Inventory and Documentation | Met | Every path | — |
| 11.1.4 | Cryptographic Inventory and Documentation | Met | Every path | — |
| 11.2.4 | Secure Cryptography Implementation | Met | Every path | — |
| 11.2.5 | Secure Cryptography Implementation | Met | Every path | — |
| 11.3.4 | Encryption Algorithms | Prove | Every path | — |
| 11.3.5 | Encryption Algorithms | Prove | Every path | — |
| 11.5.2 | Random Values | Met | Every path | — |
| 11.6.2 | Public Key Cryptography | Met | Every path | — |
| 11.7.1 | In-Use Data Cryptography | Exception | Every path | One container and one database for each client |
| 11.7.2 | In-Use Data Cryptography | Met | Every path | — |
| 12.1.4 | General TLS Security Guidance | Met | Every path | — |
| 12.1.5 | General TLS Security Guidance | Met | Every path | — |
| 12.3.5 | General Service to Service Communication Security | Exception | Every path | Encrypted links, one token for each client, firewalls |
| 13.1.2 | Configuration Documentation | Met | Every path | — |
| 13.1.3 | Configuration Documentation | Met | Every path | — |
| 13.1.4 | Configuration Documentation | Met | Every path | — |
| 13.2.6 | Backend Communication Configuration | Met | Every path | — |
| 13.3.3 | Secret Management | Exception | Every path | Keys held encrypted, one key for each client |
| 13.3.4 | Secret Management | Met | Every path | — |
| 13.4.6 | Unintended Information Leakage | Met | Every path | — |
| 13.4.7 | Unintended Information Leakage | Met | Every path | — |
| 14.2.5 | General Data Protection | Met | Every path | — |
| 14.2.6 | General Data Protection | Met | Every path | — |
| 14.2.7 | General Data Protection | Met | Every path | — |
| 14.2.8 | General Data Protection | Met | Every path | — |
| 15.1.4 | Secure Coding and Architecture Documentation | Met | Every path | — |
| 15.1.5 | Secure Coding and Architecture Documentation | Met | Every path | — |
| 15.2.4 | Security Architecture and Dependencies | Met | Every path | — |
| 15.2.5 | Security Architecture and Dependencies | Met | Every path | — |
| 15.4.1 | Safe Concurrency | Met | Every path | — |
| 15.4.2 | Safe Concurrency | Met | Every path | — |
| 15.4.3 | Safe Concurrency | Met | Every path | — |
| 15.4.4 | Safe Concurrency | Met | Every path | — |
| 16.5.4 | Error Handling | Met | Every path | — |
| 17.1.2 | TURN Server | Not applicable | — | No live audio or video |
| 17.2.5 | Media | Not applicable | — | No live audio or video |
| 17.2.6 | Media | Not applicable | — | No live audio or video |
| 17.2.7 | Media | Not applicable | — | No live audio or video |
| 17.2.8 | Media | Not applicable | — | No live audio or video |

## Links

- **Uses:** [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) (the tests).
- **Topics:** testing; security.
