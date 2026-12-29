---
title: "spec-client-app-and-deploy"
updated: "2026-12-28"
doc-id: "mb-a09cbf4e"
type: specification
tags: ["hosting", "PDLF"]
aliases: ["mb-a09cbf4e"]
---
# Mybizz — Client App and Deployment Repository (Specification)

**Scope:** Mybizz-wide. Sets the method every project follows for its client app (App 3), its deployment repository (`{slug}-deploy`) and the release image built from them. The contents of each project's own App 3 and `{slug}-deploy` are recorded in that project's architecture reference, never here.

---

## 1. The Repositories of a Project

Every project folder, `C:\dev\dev-{slug}\`, holds five repositories:

| Repository | What it is | Created in | Worked on |
|---|---|---|---|
| `{slug}-project-library` | The project's documentation for building the application | GitHub | Locally, pushed to GitHub |
| `{slug}-app1` | The development workspace, an Anvil app | Anvil | Locally, synced through GitHub to Anvil |
| `{slug}-app2` | `master_template`, the released application, an Anvil app | Anvil | Receives App 1's tagged releases |
| `{slug}-app3` | `blank_client_template`, the client app, an Anvil app | Anvil | Locally, synced through GitHub to Anvil |
| `{slug}-deploy` | The recipe for the project's release image | GitHub | Locally, pushed to GitHub |

- Every Anvil app repository is created in Anvil and synced through GitHub. Every other repository lives on GitHub only.
- App 4, a client instance, has no repository: it is one container started from the project's release image ([[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md)).
- Mgmt, the Mybizz management app, is the separate project `mb-5-mgmt`, shared by every project.
- Nothing in `{slug}-project-library` is ever packaged with, copied into or loaded by the application ([[[default:policy-global/pol-documentation-and-decisions]]](C:/dev/project-library-global/policy-global/pol-documentation-and-decisions.md)).

---

## 2. App 3 — `{slug}-app3`

### 2.1 What App 3 holds

| Part | Content |
|---|---|
| Table definitions | Every table of the features and parts the feature register gives the project, whole; no data |
| Dependencies | The project's App 2 (`master_template`); App 2's own Anvil dependencies (`m3`, and Anvil Routing where the project uses it) travel with it |
| Startup module | One module that imports the project's startup form from App 2 and opens it (section 2.3) |
| Scheduled tasks | Each one calls a background task in App 2; App 3 holds the schedule only |
| Users service settings | The sign-in methods and settings the project uses |
| README | The rule of section 2.2, as [[[default:adr-global/adr-client-instance-readme-five-app-system]]](C:/dev/project-library-global/adr-global/adr-client-instance-readme-five-app-system.md) sets out |

### 2.2 The rule

App 3 holds no form, no server module and no data. A form or server module in App 3 overrides App 2's copy for every client, and later fixes to it stop reaching clients. The release checks in `{slug}-deploy` stop any build in which App 3 holds one.

### 2.3 The startup module

The startup module imports the project's startup form from App 2 and opens it; the startup form does all sign-in checks and routing. Each project's architecture reference names its startup form. `{app2_package}` is App 2's real package name, the `package_name` of its `anvil.yaml`. For a project whose startup form is `auth.LoginForm`:

```python
from {app2_package}.auth.LoginForm import LoginForm
from anvil import open_form
open_form(LoginForm())
```

### 2.4 How App 3 is held and changed

- App 3 is created in Anvil, brought local through GitHub, worked on locally and pushed; Anvil is updated from GitHub.
- App 3 is used in Anvil only for building and checking: Anvil checks App 3's structure and its dependency on App 2, and the schema's Resolve step is done there. App 3 never serves a client from Anvil.
- App 3 changes only at a release: the release's table changes are written into App 3's table definitions (Claude edits `anvil.yaml`; David does the Resolve step in Anvil), with any new scheduled task or sign-in setting.
- Each project's App 3 is its own: its tables, scheduled tasks, first form and sign-in settings differ from every other project's.

---

## 3. The Deployment Repository — `{slug}-deploy`

### 3.1 What `{slug}-deploy` holds

| Part | Content |
|---|---|
| `Dockerfile` | Builds the release image from Anvil's official `anvilworks/anvil-app-server` image, at the one App Server version Mybizz pins |
| `requirements.txt` | Every Python package App 2's server code needs, at the versions App 1's server environment uses |
| Start script | Writes the client's two container keys into the App Server's data folder, caps the App Server's Java memory and starts the App Server with the client's settings |
| Release checks | The App 3 check (no form or server module in App 3) and the table-change check (no table or column removed, renamed or retyped since the previous release) |
| Build workflow | The GitHub Actions workflow of section 4 |
| README | The rule of section 3.2, and the statement that this repository holds no application code |

### 3.2 The rule

`{slug}-deploy` holds no application code, no client's settings and no key. Each client's settings and keys are held on the Hetzner server, readable only by the system administrator account ([[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) section 3). Every App Server version change is David's decision and passes the full test suite first.

---

## 4. The Release Image

1. The build workflow runs on a release tag of `{slug}-deploy`, named after the release: `vMAJOR.MINOR.PATCH`.
2. It checks out App 3 at the release, App 2 at the release tag and each of App 2's Anvil dependencies, side by side, each in a folder named for its package name, and names each to the App Server with `--dep-id` and its dependency ID.
3. It runs the release checks; a failed check stops the build.
4. It builds the image, signs it, and stores it as a public image in GitHub's container registry as `ghcr.io/sassycomapp/{slug}:vMAJOR.MINOR.PATCH`. The image is public, and GitHub stores and serves public images free. The image holds no settings, keys or client data; these stay in each client's settings file on the server and are written in when the container starts.
5. The workflow reports the image, its scan findings and any end-of-life software to Mgmt, and reports each weekly scan the same way, with the product's report token, held as a GitHub Actions secret ([[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-072/specification]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-072/specification.md) section 1.1). The registry keeps the last three release images of each project and every image Mgmt's answer names as in use; the others are deleted at every release.
6. The release steps that follow (testing the image, the test client instance, the staged rollout through Mgmt and rollback) are set out in [[[default:specifications-global/spec-deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md) and [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) section 6.

GitHub states that public images are stored and downloaded free, and that users are told at least one month before any charge starts. If GitHub ever charges for it, the image is built on each Hetzner application server from the same `{slug}-deploy` recipe instead, and nothing else changes.

---

## 5. Where Each Project's Own Contents Are Recorded

Each project's architecture reference holds one section, "App 3 and `{slug}-deploy`", stating that project's:

- tables applied (by reference to the feature register);
- first form opened by the startup module;
- scheduled tasks, each with its schedule and the App 2 background task it calls;
- Users service settings;
- Anvil dependencies;
- Python packages, beyond the App Server's own;
- container name and client address.

---

## 6. Scheduled Tasks Every Project's App 3 Holds

These tasks serve global features that every project applies, so every App 3 holds them. Each project's own tasks are added in its architecture reference.

| Task | Schedule (UTC) | Feature |
|---|---|---|
| Heartbeat to Mgmt: database size, usage figures, health | Every 15 minutes | f-012 |
| Nightly storage run: the backup to the client's R2 bucket, then the history moves, acting at 01:00 by the business's time zone, once per local date (f-008 specification 1.2) | Hourly | f-008 |
| Dashboard: one hourly run refreshes today's and yesterday's figures by the business's time zone, refreshes the alerts when the local hour is 02 and sends the scheduled reports when it is 06, each once per local date | Hourly | f-005 |
| Vault summary: `vault_monthly_summary` emails the previous month's Vault events | 1st of the month at 06:00 | f-002 |
| Vault key age: `vault_age_check` | Daily at 06:00 | f-002 |
| Help messages: `send_help_outbox` | Every 15 minutes | f-007 |
| Rate limits: `clean_rate_limits` | Hourly | f-009 |
| Lifecycle stages: `update_lifecycle_stages`, once per local date | Hourly | f-016 |
| Email clear-out: `purge_trash_and_spam` | Nightly | f-018 |
| Email events: `retry_ses_events` | Every 5 minutes | f-018 |
| Website chat: `purge_anonymous_chats` | Daily | f-044 |
| Front desk: `escalate_items` | Hourly | f-049 |

## Links

- **Governs:** [[[default:adr-global/adr-client-instance-readme-five-app-system]]](C:/dev/project-library-global/adr-global/adr-client-instance-readme-five-app-system.md) (App 3 stays empty); [[[default:policy-global/pol-documentation-and-decisions]]](C:/dev/project-library-global/policy-global/pol-documentation-and-decisions.md) (documentation kinds).
- **Uses:** [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (the release image in use); [[[default:specifications-global/spec-deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md) (release workflow); [[[default:anvil-docs/deployment/dependencies]]](C:/dev/project-library-global/anvil-docs/deployment/dependencies.md) (App 3 depends on App 2); [[[default:anvil-docs/client/client-code/modules]]](C:/dev/project-library-global/anvil-docs/client/client-code/modules.md) (the startup module); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (tasks App 3 holds); [[[default:anvil-docs/workflows/version-control/git/direct-checkout]]](C:/dev/project-library-global/anvil-docs/workflows/version-control/git/direct-checkout.md) (how App 3 is held and changed).
- **Topics:** hosting; PDLF.
