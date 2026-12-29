---
title: "spec-client-instance-hosting"
doc-id: "mb-0a52a7a2"
updated: "2026-12-28"
type: specification
tags: ["hosting", "security"]
aliases: ["mb-0a52a7a2"]
---
# Mybizz — Client Instance Hosting (Specification)

**Scope:** Mybizz-wide. Covers where and how every client instance (App 4) runs: the platform, the release image, the container, the database, releases, provisioning, exit, uptime, capacity, cost and the Enterprise dedicated server. It is the design of f-011 ([[[default:shared-features/shared-f-011/scope]]](C:/dev/project-library-global/shared-features/shared-f-011/scope.md)).

---

## 1. The Platform

| App | Runs on |
|---|---|
| App 1 — `{slug}-app1` | Mybizz's Anvil Business account |
| App 2 — `master_template` | Mybizz's Anvil Business account |
| App 3 — `blank_client_template` | Mybizz's Anvil Business account |
| App 4 — each client instance | A Docker container on a Mybizz Hetzner Cloud application server (one container per client), with its own database in Mybizz's Ubicloud managed PostgreSQL service (one database per client) |
| App 5 — `mb-5-mgmt`, the Mybizz management app shared by every project | Mybizz's Anvil Business account |

- Every client instance runs on the Anvil App Server, the open-source Anvil runtime (`anvil-works/anvil-runtime`). Its licence is the GNU Affero General Public License with Anvil's exception: applications run by it keep their own licence. Mybizz runs the App Server unmodified, from Anvil's official `anvilworks/anvil-app-server` image.
- **Application servers:** Hetzner Cloud `CPX42` servers (x86, 8 vCPU, 16 GB memory), Ubuntu LTS, in Nuremberg (`nbg1`). Each Mybizz project has its own servers in its own Hetzner project. Mybizz runs Docker, Caddy and the provisioning runner on each server (section 7). Operating-system security updates install automatically, and a reboot an update needs happens in the Sunday 06:00 UK maintenance window. Hetzner's automatic server backups are on for every server.
- **Database:** one Ubicloud managed PostgreSQL service in Germany, on Hetzner hardware, shared by every Mybizz project, with a standby from the first client. Ubicloud runs the database's patching, backups, point-in-time recovery and failover (section 4).
- **Firewalls:** each server's Hetzner firewall allows ports 80 and 443 from anywhere and port 22 (SSH, key only) from the developer's addresses. The database's Ubicloud firewall accepts connections only from Mybizz's Hetzner servers.
- **Web addresses and certificates:** Caddy, the web server on each application server, routes each client's domain to the client's container and obtains the domain's HTTPS certificate on demand, only for domains Mgmt has approved (section 3).
- The demo apps (`demo-cs.mybizz.live`, `demo-subs.mybizz.live`, `demo-ecom.mybizz.live`, f-014) run on Mybizz's Anvil Business account. The test client instance runs on Hetzner, as a client.

---

## 2. The Release Image

Each project's release image is defined in the project's deployment repository, `{slug}-deploy`, and built, signed and stored as [[[default:specifications-global/spec-client-app-and-deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md) sets out. Every client container of a project runs that project's release image.

---

## 3. The Container

- One Docker container per client, named `[client-name]-{vertical}`, started from the release image with a memory limit of 1 GiB and restarted by Docker whenever it stops.
- The start script caps the App Server's Java memory at 400 MB (`JAVA_TOOL_OPTIONS=-Xmx400m`). The rest of the container's memory is left for the Python processes that run the server code, the background tasks and the PDF building, so the container's memory use stays predictable.
- The provisioning runner reports each container's memory use to Mgmt. Above 80%, Mgmt raises that container's limit to 2 GiB through the runner and messages the developer. 2 GiB is the largest size Mgmt chooses ([[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md)). The client keeps its address and its data.
- **Places:** an application server holds 12 places. A 1 GiB container takes one place and a 2 GiB container takes two. The remaining memory serves the operating system, Docker, Caddy and the runner.
- **Certificates:** Caddy asks the runner before it obtains a certificate for a domain, and the runner answers yes only for a domain Mgmt has approved for one of that server's clients. A client domain proxied through Cloudflare passes the certificate check through Cloudflare.
- Each container's output is kept by Docker, rotated at 10 MB with three files kept.

### Client addresses

Caddy trusts a forwarded client address only when the request comes from one of Cloudflare's published address ranges; every limit per address counts that address.

### Security headers

Caddy adds these headers to every response of a client instance:

| Header | Value |
|---|---|
| `Strict-Transport-Security` | `max-age=31536000`. `includeSubDomains` is added only on a domain Mybizz owns (`*.fda.mybizz.live`): a client owns the other subdomains of its own domain, which may run services Mybizz does not control |
| `X-Content-Type-Options` | `nosniff` |
| `Referrer-Policy` | `strict-origin-when-cross-origin` |
| `Content-Security-Policy` | `frame-ancestors 'self'; object-src 'none'; base-uri 'self'; report-uri /_/api/security/csp-report`; on an embed path registered by the feature that serves the embed (the enquiry form of f-020 and the webchat of f-044), `frame-ancestors` lists the client's own website domains instead |
| `Permissions-Policy` | `camera=(), geolocation=(), payment=(), microphone=(self)` |
| `Cross-Origin-Opener-Policy` | `same-origin-allow-popups` |
| `Cross-Origin-Resource-Policy` | `same-origin`; on a registered embed path, `cross-origin` |

`script-src` is not set, because the Anvil runtime needs inline scripts and `eval`. Caddy removes the `Server` header. Scripts on payment pages are governed by the script list of PCI DSS SAQ A ([[[default:specifications-global/spec-regulatory-compliance-baseline]]](C:/dev/project-library-global/specifications-global/spec-regulatory-compliance-baseline.md), PCI DSS). The instance's `/_/api/security/csp-report` endpoint is rate-limited and records each policy violation in `error_log`.

### App Server settings

Each container starts the App Server with these settings, held in the client's settings file on the server, readable only by the system administrator account. The file is mounted read-only in the container at `/anvil-settings/config.yaml`. The start script writes its lines `container-secret-key` and `container-live-object-key` into the two key files (Container keys, below) and starts the App Server with `--config-file` on a copy of the file without those two lines, kept inside the container and readable by the App Server's account only. On the server the file sits in a directory only the system administrator account can enter; it belongs to `root` with group 10900 and mode 0640. The App Server's account in the container is in that group, and no account of the server is. The settings are:

| Setting | Value |
|---|---|
| `database` | The client's own database in Mybizz's Ubicloud service, over TLS with full certificate verification (`sslmode=verify-full`), with `prepareThreshold=0` so the App Server works through Ubicloud's connection pooler |
| `db-connection-pool-size` | 3 |
| `auto-migrate` | On. Off after a rollback, until the next release |
| `ignore-invalid-schema` | Off. On after a rollback, until the next release |
| `origin` | `https://` and the client's domain |
| `disable-tls` | On (Caddy ends TLS) |
| `encryption-key`, `secret` | `encryption_key`, its copy `encryption_key_value` and the platform credentials, named in [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) section 1.1 |
| `smtp-host`, `smtp-port`, `smtp-encryption`, `smtp-username`, `smtp-password` | `email-smtp.eu-west-1.amazonaws.com`, port `587`, STARTTLS, and the client's scoped SES SMTP credentials |
| `google-*`, `microsoft-*`, `facebook-*` | Left unset: no sign-in method that needs them is switched on (f-001 specification 1.1) |

### Container keys

The App Server keeps two keys in its data folder: `secret.key` and `anvil-live-object-key.txt`. A container keeps no files across restarts. Each client's two keys are created once, at provisioning, held in the client's settings file, and written into the data folder by the start script before the App Server starts. The keys stay the same through every restart and release.

### Settings backup

At provisioning and after every settings change, Mgmt keeps an encrypted copy of the client's settings file, including the master key and the two container keys, in its own database. The copy is encrypted with Mybizz's backup public key, using `age`. Only the matching private key can read it, and that key is held only in the developer's password manager. Mgmt can write copies but never read them.

### What runs in the container

- Every server function, form and background task, from App 2.
- Every scheduled task, from App 3, with no timeout.
- The management endpoints, the webhook endpoints and the inbound email endpoint `/_/api/email/inbound`.
- The heartbeat to Mgmt every 15 minutes, carrying the client's database size (Mybizz's AI gateway counts the AI and voice spend itself) ([[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md)).
- AI and voice metering and the AI request rate limit of [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md).

The instance's own `error_log`, `health_log` and `activity_log` tables carry the application's records ([[[default:adr-global/adr-observability-architecture]]](C:/dev/project-library-global/adr-global/adr-observability-architecture.md)).

---

## 4. The Database

- One Ubicloud managed PostgreSQL service, in Germany, shared by every Mybizz project. It runs the latest PostgreSQL version Ubicloud offers at set-up, and every version upgrade is the developer's decision.
- **Standby:** one standby of the same size from the first client. Ubicloud keeps it up to date and promotes it automatically when the primary fails, so clients are back within minutes.
- The service holds one database per client, each with its own database user that can reach only that client's database.
- Each client database user is created with a connection limit of 3, a statement timeout of 60 seconds and an idle-in-transaction timeout of 120 seconds ([[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md)). PostgreSQL enforces these limits itself.
- Client databases and users are created by the provisioning runner with Mybizz's provisioning database role, which may create databases and roles and nothing else (section 7).
- **Firewall:** the service accepts connections only from Mybizz's Hetzner application servers, over TLS.
- **Backups:** Ubicloud backs up the service continuously and keeps 7 days, with restore to any minute.
- **Maintenance window:** Sunday 06:00 UK time.
- On first start, the App Server builds every table in the client's empty database from App 3's table definitions.

### Capacity

Each client's App Server holds at most 3 database connections, through Ubicloud's connection pooler. Each client stores about 100 MB of data a year; files go to the client's R2 bucket. The stage follows the number of clients of every Mybizz project together.

| Stage | Clients, all projects | Service | Monthly price |
|---|---|---|---|
| 1 | 1 to 59 | `standard-2` (2 vCPU, 8 GB, 64 GB storage), with a standby | £116.22 |
| 2 | 60 to 129 | `standard-4` (4 vCPU, 16 GB, 128 GB storage), with a standby | £232.44 |
| 3 | 130 and more | `standard-8` (8 vCPU, 32 GB, 256 GB storage), with a standby | £466.37 |

Mgmt raises the service to each stage through Ubicloud's API in the next maintenance window and messages the developer ([[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md)). No client moves. Mgmt also messages the developer when the service's storage passes 80%.

---

## 5. Services Each Instance Uses

| Service | Supplier | Paid by |
|---|---|---|
| Email sent and received | Amazon SES, `eu-west-1` | Mybizz |
| Files, backups and history | The client's own Cloudflare R2 bucket, kept below 10 GB | Free tier, in the client's account |
| Speech-to-text | Groq Whisper, through Mgmt | Mybizz |
| Invoices and quotes | PDF built on the server with `reportlab`, stored in private R2 ([[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md)) | — |

---

## 6. Releases

1. App 1's tagged release is copied into App 2 as one new commit, which the developer makes; App 2 keeps its own `name` and `package_name` (Step 42). Table changes of the release are written into App 3's table definitions.
2. The release image is built from App 2, App 3 and `m3`, and stored in the registry under the release tag.
3. The image build stops if App 3 holds any form or server module ([[[default:adr-global/adr-client-instance-readme-five-app-system]]](C:/dev/project-library-global/adr-global/adr-client-instance-readme-five-app-system.md)). The table-change check compares App 3's table definitions with the previous release. The release stops if any table or column is removed, renamed or changed in type. After a project's first release, releases only add tables and nullable columns.
4. The full test suite passes on the release image.
5. The test client instance moves to the release image and passes its smoke test.
6. Mgmt's **Release** action, through each server's provisioning runner, moves every client container to the release image. Each container restarts on it; its App Server adds the release's new tables and columns to the client's database as it starts.
7. **Staged rollout:** every release goes to the test client instance, then to 10% of clients, then to all clients. Each stage passes its health check before the next starts. A failed health check rolls every moved instance back automatically ([[[default:adr-global/adr-dependency-update-model]]](C:/dev/project-library-global/adr-global/adr-dependency-update-model.md)).
8. **Signed images:** each release image is signed when it is built. Each client container runs the image by its digest, never by a tag, and the runner starts only an image whose signature verifies.
9. **Registry clean-up:** at every release, images older than the last three releases that no instance uses are deleted.
10. **Rollback:** Mgmt moves the containers back to the previous release image, with `auto-migrate` off and `ignore-invalid-schema` on. The previous release then runs on the newer schema, and the App Server never removes the newer tables and columns. The next release switches `auto-migrate` back on.

---

## 7. Provisioning

### The provisioning runner

- A small Python service, the provisioning runner, runs on every application server and calls Mgmt over HTTPS with that server's own token to take its work (`mb-5-mgmt` f-074). No inbound port is opened for it, and no server holds an Anvil Uplink key.
- The runner carries out only these functions for Mgmt: create instance, release instance, resize container, suspend instance, resume instance (the whole site, or the management endpoint only), remove instance, update settings (write the settings file and restart the container), export settings (encrypted to another server's key), approve domain, set database connection limit, create database, refresh test copy, run restore drill, replace token and update runner. Every 5 minutes it sends Mgmt its server report (each container's memory and data transfer, and the server's disk).
- Each function uses fixed commands with checked arguments; the runner never runs free-form commands.
- The runner, the server's start-up script and the Caddy settings are kept in the repository `mb-5-mgmt-deploy`, whose workflow publishes them as one signed package. A server checks the signature before it installs, and **Update runner** moves the servers to a new version one at a time ([[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-074/specification]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-074/specification.md) section 1.7).
- Each server's token and the provisioning database role's password are held on the server, readable only by the system administrator account. Mgmt keeps the token's hash, and the role's password in its Vault ([[[default:security-global/cloud/sec-client-provisioning-security]]](C:/dev/project-library-global/security-global/cloud/sec-client-provisioning-security.md)).

### Once for Mybizz

1. The Ubicloud managed PostgreSQL service in Germany, `standard-2` with one standby, its firewall and the provisioning database role (section 4).
2. A Ubicloud API key in Mgmt's Vault, used only for the service's size, storage figure and firewall.

### Once per project

1. A Hetzner project for the project, with its firewall (section 1).
2. A Hetzner API key with read and write access to that project only, in Mgmt's Vault.
3. The first application server, created by Mgmt's **Add server** action: the action orders a `CPX42` through the Hetzner API with backups on, and the server's start-up script installs Docker, Caddy and the runner and joins the server to Mgmt.
4. The server's address added to the Ubicloud firewall.
5. The test client instance: a container and a database of its own, run as a client. The Mgmt Owner makes it with `create_test_client` (`mb-5-mgmt` f-070), without a payment.

### Once per client

Mgmt's **New client** action, after registration and the client's Cloudflare set-up ([[[default:specifications-global/spec-client-activation-runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md)):

1. Chooses the server with a free place; when the project's last server has 2 places left, Mgmt starts **Add server**, and waits for it only when no server has room.
2. Creates the client's database and database user through the runner, with the user's three limits (section 4).
3. Creates the client's `encryption_key`, platform credentials ([[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) section 1.1) and two container keys.
4. Creates the client's container from the current release image, with every setting in section 3.
5. Approves the client's domain on the runner; Mgmt writes the domain's DNS record through the Cloudflare API, proxied through Cloudflare with the web application firewall, DDoS protection and bot blocking switched on.
6. Starts the container; the App Server builds the client's tables.

---

## 8. Client Exit

A client leaves when its subscription ends: at the end of the paid period after a cancellation, or 37 days after a failed renewal payment ([[[default:shared-features/shared-f-013/specification]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md) section 1.6). Mgmt closes the instance, writes all the client's data into the client's own R2 bucket, and removes the container, database and every service of the client, as [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-071/specification]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-071/specification.md) sections 1.4 to 1.6 set out. The client's place on the server is free at once.

---

## 9. Uptime and Resilience

| Failure | Effect | Response |
|---|---|---|
| One container fails | One client | Docker restarts it; if it does not recover, Mgmt recreates it from the current release image |
| One application server fails | The up to 12 clients on that server | Mgmt's **Rebuild server** action orders a new server through the Hetzner API and recreates each client's container from the release image, and restores each client's settings file from Mgmt's encrypted copy, once the developer enters the backup private key. Client data is in the database, so none is lost |
| Database primary fails | Every client, for minutes | Ubicloud promotes the standby automatically |
| Hetzner location outage | Every client of the project | **Rebuild server** for each server, in Falkenstein (`fsn1`) |
| Ubicloud service lost or suspended | Every client | Mgmt's **Rebuild** action restores every client into a new managed PostgreSQL service from each client's nightly copy, at most 24 hours of data lost, the website's images uploaded again by the Owner from the originals (f-029 rule 4; [[[default:specifications-global/spec-deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md)) |

- Every client's data is copied to the client's own R2 bucket every night, outside Hetzner and Ubicloud. Each copy is locked for its whole retention period, so no key can delete or overwrite it ([[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md)).
- **Backup check:** Mgmt checks every day that each client's nightly copy arrived, with the right date and a plausible size.
- **Restore drill:** once a month, a scratch instance on the client's own server restores that client's latest nightly copy into a scratch database in Mybizz's database service, its row counts are compared with the copy's manifest, and the scratch instance and database are removed (`mb-5-mgmt` f-073).
- **Spare place:** every project keeps at least 2 free places on its servers, so a container can always be recreated at once.
- **Uptime check:** UptimeRobot checks Mgmt's status endpoint every 5 minutes and emails the developer on a fault ([[[default:adr-global/adr-observability-architecture]]](C:/dev/project-library-global/adr-global/adr-observability-architecture.md)).

---

## 10. Conditions Before the First Paying Client

1. The full test suite passes on the release image.
2. The test client instance has run under realistic load, and its memory use and database connections are recorded against section 3 and section 4.
3. **Rebuild server** has replaced the test client instance's server, and **Rebuild** has restored the test client instance into a new database service from its nightly copy.
4. The release path has run end to end: test client instance, staged rollout, rollback.
5. The App Server reconnects by itself after its database connection is cut, and after a Ubicloud failover, both tested on the test client instance.
6. The database service is at its stage of section 4, its firewall refuses a connection from outside Mybizz's servers, and each client database user carries its three limits.

---

## 11. Monthly Cost

Each cost is shown in GBP. Costs billed in US dollars or euros are converted at Mybizz's planning rates (spec-client-billing section 2).

| Item | Monthly cost | Basis |
|---|---|---|
| Anvil Business account (Apps 1, 2, 3, 5 and the demo instances) | £87.00 | Per Mybizz account |
| Application server `CPX42`, with backups and its IPv4 address | £69.96 | Per 12 places, per project |
| Dedicated application server `CCX33`, with backups and its IPv4 address | £139.02 | Per Enterprise client |
| Ubicloud managed PostgreSQL, with a standby | £116.22 to £466.37 | By stage (section 4), shared by every project |
| Release image registry | £0 | GitHub container registry, public images |
| Uptime check | £0 | UptimeRobot free plan |

For one project, with the test client instance taking one place:

| Clients | Servers | Application servers | Database (stage) | Total |
|---|---|---|---|---|
| 10 | 2 | £139.92 | £116.22 | £256.14 |
| 50 | 5 | £349.80 | £116.22 | £466.02 |
| 100 | 9 | £629.64 | £232.44 | £862.08 |

The database is shared, so a second project adds only its own application servers until the stage changes. Not in these figures: the usage costs per client (email, AI and voice), Paddle's fee, the Anvil account and Mybizz-Live Ltd's company costs. The company's figures are in `mybizz-live-budget.xlsx`.

---

## 12. The Enterprise Dedicated Server

The Enterprise plan as sold is in [[[default:adr-global/adr-tiers-model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md), Enterprise. Its container memory and database connections are in [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md).

### The server

- One Hetzner Cloud `CCX33` (8 dedicated vCPU, 32 GB memory) per Enterprise client, in the product's Hetzner project, in `nbg1`, with backups on and the project's firewall (section 1). It runs Docker, Caddy and the provisioning runner like every application server, and holds only that client's instance and its test copy.
- The client's container runs the product's release image with the Enterprise memory limit, Java memory capped at 2 GB (`-Xmx2g`), and `db-connection-pool-size` equal to the client database user's Enterprise connection limit. It is never resized ([[[default:shared-features/shared-f-011/decisions/adr-automatic-resizing]]](C:/dev/project-library-global/shared-features/shared-f-011/decisions/adr-automatic-resizing.md)).
- The client's database stays in Mybizz's Ubicloud service, and counts as one client for the database stage (section 4).

### Moving onto the dedicated server

Mgmt's **Move to Enterprise** action, when the Enterprise plan starts (f-013), at a time the client's Owner chooses:

1. Orders the `CCX33` through the Hetzner API; its start-up script installs Docker, Caddy and the runner, and joins the server to Mgmt. The server's address is added to the Ubicloud firewall.
2. Raises the client database user's connection limit to the Enterprise limit.
3. Stops the container on the shared server, so that two containers never run on one database, then creates the client's container on the new server from the current release image, with the client's settings file, and approves the client's domain on the new runner.
4. Changes the client's DNS record to the new server through the Cloudflare API; once the new container answers its health check, removes the stopped container from the shared server. The place on the shared server is free at once. On any failure the new container is removed and the old one started again.
5. Creates the test copy.

The client's database and domain do not change and no data is copied; the client's instance is unavailable only from the stop until the DNS change takes effect.

### The test copy

- A second container on the same server, `[client-name]-{vertical}-test`, of 2 GiB, at `test.` and the client's domain, with its own database and database user in the Ubicloud service (limit 3), and the `test_copy` platform setting on. The setting is held with the platform credentials as an App Server `secret` option, outside the database, because the test copy's tables are copied from the client's.
- The runner's `refresh_test_copy` fills the test copy's database from the client's database with every table that holds no personal data under f-009's registration, and the client's active team members' accounts. It copies the files those rows refer to into the test copy's own media columns, and no customer, no Vault entry and no history. Mgmt runs it when the test copy is created, and the Owner asks for it again from Mgmt's client page (f-074).
- The test copy holds no key to the client's bucket, so no backup, history, audit, email, webhook or export in it can reach the test copy; it takes payments only with the provider's test-mode keys, which the Owner enters in the test copy's own Vault; it sends email only to the client's team members ([[[default:shared-features/shared-f-011/specification]]](C:/dev/project-library-global/shared-features/shared-f-011/specification.md) section 1.1).
- Releases reach the test copy at the test client instance stage, and the client's live container with the product's other clients, on the same day (section 6).

### Backups, failure and rebuild

- The client's data has the backups of every client: Ubicloud's, and the nightly copy to the client's own bucket (section 9). The test copy's database has no backup of its own; `refresh_test_copy` rebuilds it.
- **Rebuild server** works on a dedicated server as on any server, ordering a `CCX33`.

### Leaving the Enterprise plan

When the Enterprise plan ends and the subscription continues, Mgmt's **Move to shared** action stops the client's container and creates it on a shared server with a free place, at 2 GiB, lowers the database user's connection limit to the standard limit, moves the DNS record and the domain approval, then, once the new container passes its health check, deletes the test copy's container and database and the dedicated server; on any failure the new container is removed and the old one started again. When the subscription ends, the exit of section 8 applies, and the dedicated server and test copy are removed with it.

---

## Related Documents

| Document | Relationship |
|---|---|
| [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md) | The five apps and their roles |
| [[[default:adr-global/adr-client-instance-architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md) | The decision this specification carries out |
| [[[default:specifications-global/spec-deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md) | Release, rollback, backup and failure procedures |
| [[[default:adr-global/adr-tiers-model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md) | Price and subscription terms |
| [[[default:shared-features/shared-f-013/specification]]](C:/dev/project-library-global/shared-features/shared-f-013/specification.md) | How clients pay, and the exit of a client that does not pay |

## Links

- **Governs:** [[[default:adr-global/adr-client-instance-architecture]]](C:/dev/project-library-global/adr-global/adr-client-instance-architecture.md) (what an instance holds); [[[default:adr-global/adr-dependency-update-model]]](C:/dev/project-library-global/adr-global/adr-dependency-update-model.md) (releases); [[[default:adr-global/adr-fair-use-limits]]](C:/dev/project-library-global/adr-global/adr-fair-use-limits.md) (database limits); [[[default:adr-global/adr-observability-architecture]]](C:/dev/project-library-global/adr-global/adr-observability-architecture.md) (monitoring); [[[default:adr-global/adr-tiers-model]]](C:/dev/project-library-global/adr-global/adr-tiers-model.md) (price and Enterprise); [[[default:adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency]]](C:/dev/project-library-global/adr-global/adr-monetary-precision-stripe-minor-unit-scaling-and-webhook-idempotency.md) (webhooks).
- **Uses:** [[[default:security-global/cloud/sec-client-provisioning-security]]](C:/dev/project-library-global/security-global/cloud/sec-client-provisioning-security.md) (provisioning security); [[[default:specifications-global/spec-deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md) (releases and rebuild); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (secrets in the settings file); [[[default:shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover]]](C:/dev/project-library-global/shared-features/shared-f-008/decisions/adr-client-r2-storage-and-exit-handover.md) (client exit and storage); [[[default:shared-features/shared-f-011/specification]]](C:/dev/project-library-global/shared-features/shared-f-011/specification.md) (resizing); [[[default:shared-features/shared-f-012/decisions/adr-mybizz-management-visibility]]](C:/dev/project-library-global/shared-features/shared-f-012/decisions/adr-mybizz-management-visibility.md) (management endpoints); [[[default:anvil-docs/deployment/on-site]]](C:/dev/project-library-global/anvil-docs/deployment/on-site.md) (the Anvil App Server); [[[default:anvil-docs/enterprise/deployment/docker]]](C:/dev/project-library-global/anvil-docs/enterprise/deployment/docker.md) (running it in Docker); [[[default:anvil-docs/deployment/custom-domains]]](C:/dev/project-library-global/anvil-docs/deployment/custom-domains.md) (client addresses).
- **Topics:** hosting; security.
