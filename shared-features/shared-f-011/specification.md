---
title: "shared-f-011-specification"
updated: "2026-12-28"
doc-id: "mb-32bcb65f"
type: feature
tags: ["hosting", "security"]
aliases: ["mb-32bcb65f"]
---
# shared-f-011 — Specification

Rule numbers are those of `scope.md`. The hosting design is held once in [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) ("Hosting" below); this specification names where each part is and what the instance's own code does.

## 1. Behaviour

| Rule | Where it is designed |
|---|---|
| 1 | Hosting sections 1 to 4 |
| 2 | Hosting section 6 |
| 3 | Hosting section 7 |
| 4 | Hosting sections 3 and 4, and the automatic-resizing decision |
| 5 | adr-fair-use-limits |
| 6 | Hosting section 3, Security headers |
| 7 | Hosting section 9 |
| 8 to 11 | Hosting section 12 |

### 1.1 What the instance's own code does

1. The start script of the release image (`{slug}-deploy`) writes the two container keys into the data folder and starts the App Server with the settings of Hosting section 3.
2. `is_test_copy()` reads the `test_copy` platform setting, an App Server `secret` option (shared-f-002 specification section 1.1), held outside the database because the test copy's tables are copied. In a test copy:
   - an email to an address that is not an active team member's is not sent, and `email_held` is written to the audit trail with the message's row id (f-018);
   - the test copy holds no key to the client's bucket; the nightly storage run and every bucket action are skipped (f-008);
   - the payment provider is used only with keys of its test mode (f-032);
   - a banner on every page says "Test copy: no real payments or customer messages".

## 2. Server functions

The instance has no server function of its own for f-011. The provisioning runner's functions, called by Mgmt, are those of Hosting section 7.

| Function | Used by | Does |
|---|---|---|
| `is_test_copy` | f-008, f-018, f-032, every layout | 1.1 step 2 |

## 3. Data flow

| Table | Read | Written |
|---|---|---|
| Every table not registered as holding personal data (f-009), and the files its rows refer to | The runner's `refresh_test_copy` | The test copy's database, by `refresh_test_copy` |

## 4. Integrations

Hetzner Cloud, Ubicloud and Cloudflare, each reached only by Mgmt and the provisioning runner (Hosting section 7).

## 5. Security

- **Isolation:** one container, one database and one database user per client (rule 1).
- **Runner:** fixed commands with checked arguments, outbound only (Hosting section 7; [[[default:security-global/cloud/sec-client-provisioning-security]]](C:/dev/project-library-global/security-global/cloud/sec-client-provisioning-security.md)).
- **Headers:** rule 6.
- **Test copy:** no customer personal data, no Vault entry, no live payment key and no bucket key is in it (rule 10).

## 6. Text and languages

The test-copy banner exists in English, French, German, Spanish and Italian, in the user's language (f-006).

## Links

- **Governs:** [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (the hosting design); [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (per-client limits); [[[default:security-global/cloud/sec-client-provisioning-security]]](C:/dev/project-library-global/security-global/cloud/sec-client-provisioning-security.md) (the provisioning runner); [[[default:specifications-global/spec-security]]](C:/dev/project-library-global/specifications-global/spec-security.md) (server functions and roles); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (texts in five languages).
- **Uses:** [[[default:anvil-docs/deployment/on-site]]](C:/dev/project-library-global/anvil-docs/deployment/on-site.md) (running the app on the App Server); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (the test_copy platform setting); [[[default:shared-features/shared-f-018/scope]]](C:/dev/project-library-global/shared-features/shared-f-018/scope.md) (email held in a test copy); [[[default:shared-features/shared-f-032/scope]]](C:/dev/project-library-global/shared-features/shared-f-032/scope.md) (test-mode payment keys only); [[[default:shared-features/shared-f-008/scope]]](C:/dev/project-library-global/shared-features/shared-f-008/scope.md); [[[default:shared-features/shared-f-009/scope]]](C:/dev/project-library-global/shared-features/shared-f-009/scope.md); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md).
- **Built from:** [[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md); [[[default:shared-features/shared-f-011/shared-f-011-schema]]](C:/dev/project-library-global/shared-features/shared-f-011/shared-f-011-schema.md).
- **Tested by:** [[[default:shared-features/shared-f-011/tests]]](C:/dev/project-library-global/shared-features/shared-f-011/tests.md).
- **Topics:** hosting; security.
