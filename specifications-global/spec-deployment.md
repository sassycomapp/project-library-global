---
title: "spec-deployment"
doc-id: "mb-4a8a251d"
updated: "2026-12-28"
type: specification
tags: ["hosting", "testing"]
aliases: ["mb-4a8a251d"]
---
# Mybizz — Deployment Specification

**Scope:** Mybizz-wide. Covers the five apps' roles in deployment, the release workflow, rollback procedures, schema changes, backup and failure scenarios.

---

## 1. Deployment Model

Every project has App 1, App 2 and App 3 and its deployment repository `{slug}-deploy`; Mgmt, `mb-5-mgmt`, is one app shared by every project (see [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md)). Each app has one environment and one database; Mybizz uses no staging environment. Apps 1, 2, 3 and 5 run on Mybizz's Anvil Business account. Each client instance runs on the Anvil App Server on a Mybizz Hetzner application server ([[[default:specifications-global/spec-client-instance-hosting|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md)).

| App | Role in deployment |
|---|---|
| App 1 — `{slug}-app1` | Development. Features are built and tested here, and each release is tagged here (`vMAJOR.MINOR.PATCH`). |
| App 2 — `master_template` | The release. It holds App 1's latest released tag, equal to it except for App 2's own `name` and `package_name` in `anvil.yaml`. |
| App 3 — `blank_client_template` | The client app: the released table definitions, the startup module and the scheduled tasks. |
| Release image | App 3, App 2 and App 2's Anvil dependencies on the pinned App Server, built once per release from the project's `{slug}-deploy` repository and stored under the release tag ([[[default:specifications-global/spec-client-app-and-deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md)). |
| App 4 — each client instance | One container running the release image, with its own database. |
| App 5 — `mb-5-mgmt`, Mybizz management | Receives heartbeats and events; sends control calls; runs the New client, Release and Remove actions through each application server's provisioning runner. |

Testing before release happens on the Anvil App Server on the developer's computer, on the release image, and on the test client instance, not in a staging environment. The test client instance is a client instance of its own, on a Mybizz Hetzner application server, holding test data only.

---

## 2. Release Workflow

### The Update Flow

```
App 1 (tagged release, e.g. v1.4.0)
    ↓ the tag's file tree is copied into App 2 as one new commit (Step 42)
App 2 — master_template + App 3 — blank_client_template
    ↓ built into the release image
Test client instance (Step 51)
    ↓ tested (Steps 42A, 43 and 52), then Mgmt's Release action (Step 44)
Every client instance
```

### Release Steps

1. **Feature complete** in App 1, and signed off (`build-verified`)
2. **Release ready:** every test passes and no High or Critical finding is open (Step 41)
3. **Tag** the release in App 1
4. **Platform of the product** (Step 50): the product's application server is joined to Mgmt
5. **Copy** the release into App 2 (Step 42): the tag's complete file tree is copied over App 2's as one new commit; App 2 keeps its own `name` and `package_name`; nothing is force-pushed. The agent prepares the copy and checks that the two trees are equal except for those two lines, and the developer commits it. The agent writes the release's table changes into App 3's table definitions, and the developer does the Resolve step in Anvil
6. **Build** the release image and store it under the release tag
7. **Check** the table definitions: the table-change check passes
8. **Test** the release image: the whole test suite passes on it
9. **Release to the test client instance** (Step 51): the developer enters the release notes, confirms the suite passed and starts the test release in Mgmt
10. **Test on the test client instance:** release regression (Step 42A), client instance check (Step 43), then the launch conditions (Step 52: all at a first release, small parts later)
11. **Release to every client instance** (Step 44, the gate): the developer starts the rollout in Mgmt
12. **Release notification:** Mgmt emails it to clients when the release completes

Mgmt backs up each instance (`pre_release_backup`) as it moves it to a release. Only Mgmt creates, moves, rolls back or removes a client instance, the test client instance included.

### The first release

Release numbers are `vMAJOR.MINOR.PATCH`; a tag is never moved or used twice, and `v0.9.x` is for rehearsal only. At a first release nothing came before to roll back to, so Step 42 builds three images from the same commits, differing only in the version number.

1. **Step 42:** `v1.0.0` is built, scanned, signed and passes the whole suite; then `v0.9.1`, then `v0.9.0`. The last one reported is the one Mgmt uses for the test client.
2. **Step 51:** Mgmt creates the test client instance from `v0.9.0`.
3. **Step 51:** the developer runs `v0.9.0` through Mgmt's release stages. It completes and is the current release.
4. **Step 51, first product only:** the rehearsal client registers through the real registration page and pays in Paddle's sandbox. Mgmt creates its instance by itself.
5. **Step 51:** the developer releases `v0.9.1` (test client, then 10%, then all) and rolls it back. Every instance is on `v0.9.0` again, with no data lost.
6. **Step 51:** the developer starts the test release of `v1.0.0`. The test client instance runs it.
7. **Steps 42A, 43 and 52** test `v1.0.0`.
8. **Step 44:** the gate. The developer starts the rollout. `v1.0.0` completes and is the current release.

- Mgmt asks for release notes and a confirmed suite for every release. A rehearsal version's note is one line in each language. The suite's result on `v1.0.0` stands for it, because the commits are the same.
- The rehearsal versions reach only the test client and the rehearsal client. No public registration is open, so the gate at Step 44 stands before every real client.
- `v0.9.1` is rolled back for good; Mgmt never releases it again.
- A second or later product does the same without the rehearsal client.

### Pre-Release Checklist

Before Mgmt's Release action runs:

- [ ] Every feature of the release has passed `build-verified`
- [ ] The table-change check passes: no table or column is removed, renamed or retyped
- [ ] Every table change is recorded in the schema migration log
- [ ] Release notes written
- [ ] Vault and integration dependencies documented if changed
- [ ] The whole test suite passes on the release image, as [[[default:security-global/requirements/sec-requirements-pre-merge-master-template]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-pre-merge-master-template.md) requires
- [ ] The test client instance runs the release and passes its smoke test
- [ ] The release image's signature verifies
- [ ] The image scan shows no high or critical finding older than 14 days, and no end-of-life software

---

## 3. Staged Rollout

Every release is staged ([[[default:adr-global/adr-dependency-update-model|Dependency Update Model]]](C:/dev/project-library-global/adr-global/adr-dependency-update-model.md)):

1. Mgmt's Release action moves the test client instance to the new release image, by its digest
2. Then 10% of client instances
3. Then every client instance

Each stage passes its health check before the next starts: every container in the stage runs the new image by its digest, sends a heartbeat within 30 minutes and shows no rise in errors. A failed health check rolls every instance the release has moved back automatically (section 4), stops the release and messages the developer ([[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-072/specification]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-072/specification.md)). At every release, the image build workflow deletes images older than the last three releases that no instance uses, and cleans the registry's storage.

---

## 4. Rollback

Rollback moves client instances back to the previous release image. It is not a code revert.

**Steps:**
1. Identify the last good release tag
2. Mgmt moves the affected client instances to that release image, with `auto-migrate` off and `ignore-invalid-schema` on
3. Verify the rollback on the test client instance and in the heartbeats
4. The next release switches `auto-migrate` back on

A release only adds tables and nullable columns, so the previous release runs on the newer schema and no data is lost.

---

## 5. Schema Changes

### The Rule

- A business's first release sets its full schema.
- Every later release only adds tables and nullable columns. It never removes, renames or retypes a table or column.
- The table-change check in the project's `{slug}-deploy` repository compares App 3's table definitions with the previous release and stops any release that breaks the rule.

### Process

1. Apply the schema change in App 1, and record it in the project library's schema migration log (Step 17)
2. Test it on the local App Server and on the test client instance
3. Write the same change into App 3's table definitions (Step 42)
4. The table-change check passes
5. The release image carries the change to every client instance; each client's App Server adds the new tables and columns when its container starts on the release

A column that is no longer used stays in place, unused. It is never removed from a client's database.

---

## 6. Backup

### Backup Points

| Event | Action |
|---|---|
| Continuously | Ubicloud backs up the database service, kept for 7 days, with restore to any minute |
| Every night | Every client instance copies its data to its own R2 bucket |
| Before a test run on hosted App 1 | Back up App 1 |
| After a passing test run on hosted App 1 | Back up App 1 (known good state) |
| Before an instance is moved to a release | Mgmt calls the instance's `pre_release_backup` |
| Never | Back up a failing state |

Test runs on the local Anvil App Server need no backup: they start from an empty database each time.

### Backup Checks

- **Daily:** Mgmt checks that each client's nightly copy arrived, with the right date and a plausible size.
- **Monthly:** the restore drill. A scratch instance on the client's own server restores that client's latest nightly copy into a scratch database in Mybizz's database service, its row counts are compared with the copy's manifest, and the scratch instance and database are removed (`mb-5-mgmt` f-073).
- Each client's backup copies sit under `backups/` in its R2 bucket, and each copy is locked for its whole retention period: a daily copy (`backups/daily/`, the last 7 kept) for 7 days, and a weekly copy (`backups/weekly/`, the last 4 kept) for 28 days. No key, Mybizz's included, can delete or overwrite a copy while it is locked.

### Backup Method

- Git commit and release tag (code)
- The release image in GitHub's container registry, under its release tag (running code)
- Ubicloud's backups of the database service (data)
- Each client instance's copy in its own R2 bucket (data, outside Hetzner and Ubicloud)

---

## 7. Client Instances

Each client instance is one container running the release image, with its own database. Deployment to client instances is through the release image:

- **Code updates:** Mgmt's Release action
- **Schema updates:** carried by the release image; applied by each client's App Server as its container starts
- **Configuration updates:** per client instance, in its settings file on the server, through Mgmt and the runner

### Post-Release Verification

After every release:

1. Verify the test client instance runs the release and passes its smoke test
2. Check each instance's heartbeat for its release version and schema fingerprint
3. Check `error_log` for new errors
4. Verify background tasks are running (heartbeat)

---

## 8. Failure Scenarios

Mybizz's Anvil account holds Apps 1, 2, 3 and 5. Each Mybizz project's own Hetzner project holds its application servers, its test client instance and its client instances. Mybizz's Ubicloud service holds every client database. Documented responses for each scenario:

| Scenario | Detection | Recovery | Prevention |
|---|---|---|---|
| Anvil account suspension | Email from Anvil; App 1, App 2 and App 5 unavailable | Client instances keep running; contact Anvil support; releases and provisioning wait until Mgmt is back | Monitor billing status |
| One client container fails | That client's heartbeats stop | Docker restarts the container; if it does not recover, Mgmt recreates the container from the current release image | Container size checked against the client's use in Mgmt |
| One application server fails | The heartbeats of every client on that server stop; the runner stops reporting | Mgmt's **Rebuild server** action orders a new server and recreates each client's container from the release image; no data is lost | Two free places kept on every project's servers; Hetzner server backups |
| Database primary fails | Database errors in heartbeats | Ubicloud promotes the standby automatically; clients are back within minutes | Standby from the first client |
| Hetzner location outage | Every client's heartbeats stop; UptimeRobot reports Mgmt's status endpoint fault | **Rebuild server** for each server in Falkenstein (`fsn1`) | Release images in GitHub's registry; encrypted settings copies in Mgmt's database, their private key in the developer's password manager |
| Ubicloud service lost or account suspended | Database errors in every heartbeat | Mgmt's **Rebuild** action (section 10); the website's images are not in the copies, so the Owner uploads them again from the originals (f-029 rule 4) | Locked R2 backup copies; the rebuild tested before the first paying client |
| Account compromise | Unauthorized changes, unknown collaborators | Contact the provider's support; rotate all credentials; audit all instances; follow the project's incident response plan | Hardware security keys on every supplier account; scoped Hetzner and Ubicloud keys; the database firewall; locked nightly copies |

## 9. Rollback Trigger Thresholds

Quantitative triggers for immediate vs. considered rollback, measured against production
instances:

**Immediate rollback** (do not wait for investigation):
- Error rate > 10% across instances
- Critical functionality broken (booking, payments, login)
- Data corruption detected
- Security vulnerability introduced

**Considered rollback** (investigate, then decide):
- Error rate > 5% across instances
- Performance degradation > 50% (response time, throughput)
- Increasing pattern of customer complaints

Rollback mechanism: Mgmt moves the client instances back to the previous release image (section 4).

---

## 10. Rebuild

Mgmt's **Rebuild** action restores every client into a new managed PostgreSQL service when Mybizz's Ubicloud service is lost. **Rebuild server** replaces one application server ([[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) section 9).

1. The developer creates a new Ubicloud service at the current stage of [[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md), with its standby and its firewall, and enters its address and provisioning role in Mgmt's Vault.
2. The developer enters the new service's address and provisioning role in Mgmt's Vault, then starts **Rebuild** in Mgmt.
3. Through each server's runner, Mgmt creates each client's database and database user with its three limits.
4. Mgmt points each client's container to its new database and restarts it, which builds the empty tables.
5. Each client's data is restored from the client's latest nightly copy in its R2 bucket. At most 24 hours of data is lost.
6. Each client is checked by its heartbeat; Mgmt reports every client restored and any that failed.
7. Mgmt messages every client about the interruption.

The rebuild restores the test client instance into a new database service before the first paying client ([[[default:specifications-global/spec-client-instance-hosting|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) section 10).

## Links

- **Governs:** [[[default:adr-global/adr-dependency-update-model]]](C:/dev/project-library-global/adr-global/adr-dependency-update-model.md) (the update model).
- **Uses:** [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md) (the five apps); [[[default:specifications-global/spec-client-app-and-deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md) (the deployment repository); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (instances and containers); [[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md) (capacity); [[[default:security-global/requirements/sec-requirements-pre-merge-master-template]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-pre-merge-master-template.md) (checks before release); [[[default:anvil-docs/workflows/version-control/git/quickstart]]](C:/dev/project-library-global/anvil-docs/workflows/version-control/git/quickstart.md) (tags and copies between apps); [[[default:anvil-docs/deployment/environments/environments-and-code]]](C:/dev/project-library-global/anvil-docs/deployment/environments/environments-and-code.md) (published versions).
- **Topics:** hosting; testing.
