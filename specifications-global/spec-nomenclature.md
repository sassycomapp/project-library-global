---
title: "spec-nomenclature"
doc-id: "mb-a3648afc"
updated: "2026-12-28"
type: specification
tags: ["documents", "PDLF"]
aliases: ["mb-a3648afc"]
---
# Nomenclature and Naming Conventions

## How this document works

This is the nomenclature document for everything common to Mybizz's systems. Every common name and term is defined here, once.

- **Part 1** applies to everything: PDLF and every application.
- **Part 2** holds names used only by PDLF.

The terms of one application are defined in that application's own `docs-local\GLOSSARY.md`, never here. A term is defined in exactly one place. Part 2 holds only what is unique to PDLF; anything shared moves to Part 1. When a name is agreed in discussion, it is written here before anything relies on it.

Why one document for common names: separate nomenclature documents overlap, and the same term ends up meaning different things in different places. An application's own terms are kept with that application, because nothing else uses them.

---

## Part 1 — Common to everything

### 1.1 Documents

| Element | Convention | Example |
|---|---|---|
| Document file | lowercase kebab-case `.md` | `platform-architecture.md` |
| ADR file | `adr-{kebab-case-name}.md` | `adr-amazon-ses-email-and-crm.md` |
| Front matter | `title` (the filename without `.md`), `doc-id`, `updated` | |

`doc-id` is a permanent code (`mb-xxxxxxxx`) added by the commit hook, never written by hand. Links between documents are written by agents as `[[name]]` and converted by the commit hook into the standard form; their rules belong to mybizz-os, not to this document.

### 1.2 Repositories and paths

| Element | Convention | Example |
|---|---|---|
| Project slug | the project's short name, lowercase, hyphens kept, supplied once at Step 11 | `mb-3-cs` |
| Project folder | `C:\dev\dev-{slug}\` | `C:\dev\dev-mb-3-cs\` |
| Code repositories | `{slug}-app1`, `{slug}-app2`, `{slug}-app3` (Anvil apps) and `{slug}-deploy` (the release image definition, GitHub only); full path `C:\dev\dev-{slug}\{slug}-app{n}\` and `C:\dev\dev-{slug}\{slug}-deploy\`. Client instances have no repository; they run on Mybizz's Hetzner application servers. Mgmt is the separate project `mb-5-mgmt` | `mb-3-cs-app1` |
| Documentation repository | `dev-{slug}\{slug}-project-library\`, one per project | `dev-mb-3-cs\mb-3-cs-project-library\` |
| GitHub organisation | `sassycomapp` | |

Every repository carries the slug as a prefix so that a project's repositories sort together on GitHub.

**Rule:** plain-language text may use the short forms above. Any command the agent runs uses the full absolute path, because a short form is not something the operating system can act on. The `dev-{slug}\` segment is never dropped from the documentation repository's path.

### 1.3 Global and local folders

Every folder in `project-library-global` has a matching local folder in each project's documentation repository. The local folder holds only what is true of that one project.

| Global | Local |
|---|---|
| `adr-global` | `adr-local` |
| `docs-standard-global` | `docs-standard-local` |
| `policy-global` | `policy-local` |
| `specifications-global` | `specifications-local` |

### 1.4 The five apps

| App | Role name | Anvil app and repository | Example (`mb-3-cs`) |
|---|---|---|---|
| App 1 — development workspace | development workspace | `{slug}-app1` | `mb-3-cs-app1` |
| App 2 — published dependency | `master_template` | `{slug}-app2` | `mb-3-cs-app2` |
| App 3 — client app | `blank_client_template` | `{slug}-app3` | `mb-3-cs-app3` |
| App 4 — client instance | `[client-name]-{vertical}` | no repository: a Docker container on a Mybizz Hetzner application server, running the release image defined in `{slug}-deploy` | `[client-name]-cs` |
| App 5 — Mybizz management app, shared by every project | `mb-5-mgmt` | `mb-5-mgmt`, in its own project folder `C:\dev\dev-mb-5-mgmt\` | `mb-5-mgmt` |

### 1.5 Mybizz business terms

The parties, roles and every other term common to the Mybizz applications (client, owner, customer, visitor, the five roles, system currency, display currency and the rest) are defined once in [[[default:specifications-global/glossary]]](C:/dev/project-library-global/specifications-global/GLOSSARY.md). This section holds the names Mybizz uses for itself and for what it builds.

| Term | Meaning |
|---|---|
| Mybizz | The brand, used in every product, document and message. |
| Legal party | The party named wherever a legal party is named: agreements, Paddle, policies and invoices. Who the legal party is, is a business fact: [[[data-mybizz-mgt:business/mybizz-live/mybizz-live-business-plan]]](C:/data-mybizz-mgt/business/mybizz-live/mybizz-live-business-plan.md). |
| mybizz.live | Mybizz's web domain. |
| `mybizz` | The generic name of every folder and repository that serves no single project, such as `data-mybizz-mgt`, `C:\mybizz`, `mybizz-os-docs` and `mybizz-scripts`. |
| Markets | The United States, Canada, the United Kingdom and the European Union. |
| Project | One of the four Mybizz projects, named by its slug: `mb-1-fda`, `mb-2-subs`, `mb-3-cs`, `mb-4-ecom`. Each project builds one Mybizz application that clients subscribe to. "Project" is the term used for these four in design, build and architecture work; the feature register, the feature folders and the business documents call the applications products. |
| Master template | `master_template`, the published dependency holding all server logic and forms for every client instance. |
| The Vault | The encrypted store for a client's API keys and secrets. |
| Client instance | One client's own Anvil App Server, in its own container on a Mybizz Hetzner application server, with its own database in Mybizz's Ubicloud service, running the release image. |
| Data isolation | Every client instance is a separate App Server with a separate database. No database is ever shared between clients. |
| Updates | A client instance receives every release through the release image and Mgmt's Release action. |

### 1.6 Anvil application code

**Forms:** `{Entity}{Type}Form`.

| Type | Purpose | Example |
|---|---|---|
| `ListForm` | Listing and browsing | `ContactListForm` |
| `EditorForm` | Create or edit | `ContactEditorForm` |
| `ViewerForm` | Read-only detail | `ContactViewerForm` |
| `DashboardForm` | Summary with metrics | `DashboardForm` |
| `Page` | Public read-only page | `PolicyPage` |

**Packages:** lowercase, by feature (`auth/`, `bookings/`); server packages carry `server_` (`server_bookings/`).

**Modules:** lowercase with underscores.

| Module | Pattern | Example |
|---|---|---|
| Server service | `{purpose}_service.py` | `booking_service.py` |
| Server integration | `{purpose}_integration.py` | `stripe_integration.py` |
| Client utility | `{purpose}_utils.py` | `validation_utils.py` |
| Client helper | `{purpose}_helpers.py` | `navigation_helpers.py` |

**Components:** every component's Python name starts with its type's prefix, followed by its purpose in lowercase with underscores, for example `btn_save` or `txt_email`.

Theme components (`m3-custom-theme`):

| Component | Prefix |
|---|---|
| Avatar | `av_` |
| AvatarMenu | `avm_` |
| Badge | `bdg_` |
| BottomSheet | `bsh_` |
| Button | `btn_` |
| ButtonGroup | `bgrp_` |
| ButtonMenu | `bmenu_` |
| Card | `card_` |
| CardContentContainer | `cc_` |
| Carousel | `car_` |
| Checkbox | `cb_` |
| Chip | `chip_` |
| CircularProgressIndicator | `cpi_` |
| DatePicker | `dp_` |
| Dialog | `dlg_` |
| Divider | `div_` |
| DropdownMenu | `dd_` |
| FabMenu | `fabm_` |
| FileLoader | `fu_` |
| FloatingActionButton | `fab_` |
| Heading | `hdg_` |
| IconButton | `ibtn_` |
| IconButtonMenu | `ibm_` |
| InteractiveCard | `icard_` |
| LinearProgressIndicator | `lpi_` |
| Link | `lnk_` |
| ListItem | `li_` |
| LoadingIndicator | `load_` |
| MenuItem | `mnu_` |
| NavigationBar | `navbar_` |
| NavigationLink | `nav_` |
| PaneLayout | `pane_` |
| RadioButton | `rb_` |
| RadioGroupPanel | `rg_` |
| SearchBar | `srch_` |
| SidesheetContent | `side_` |
| Slider | `sld_` |
| SplitButton | `split_` |
| Switch | `sw_` |
| Tabs | `tabs_` |
| Text | `text_` |
| TextArea | `txt_` |
| TextBox | `txt_` |
| TimePicker | `tp_` |
| ToggleIconButton | `tib_` |
| Toolbar | `tbar_` |
| TopAppBar | `appbar_` |

A decorative IconButton, with no click event, takes `ico_` instead of `ibtn_`, for example `ico_empty_vault`.

Anvil standard components, used only where `approved_components` in `ts-config.yaml` lists them:

| Component | Prefix |
|---|---|
| ColumnPanel | `col_` |
| FlowPanel | `flow_` |
| LinearPanel | `lin_` |
| GridPanel | `grid_` |
| DataGrid | `dg_` |
| DataRowPanel | `drp_` |
| RepeatingPanel | `rp_` |
| Image | `img_` |
| Spacer | `sp_` |
| Timer | `tmr_` |
| Plot | `plot_` |
| RichText | `rt_` |

Rules:

1. Only the components [[[default:specifications-global/spec-ui-standards|UI Standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) allows are used. `Label` is banned; the theme's `Text` replaces it.
2. An event handler is named `<component name>_<event>`, with the event exactly as the theme's inventory names it, for example `btn_save_click`, `txt_email_pressed_enter` or `dd_status_change`. The handler is a method of the form, wired with `@handle("<component name>", "<event>")`.
3. A component added to the theme takes its prefix in this table in the same change that adds it.

**Data tables:** table names lowercase with underscores, no prefix; link columns `{table}_id` or the singular name of the target table; `created_at` on every table; `updated_at` on every table whose rows are edited after creation; `metadata` (Simple Object) on every core table, as [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md) common aspect 4 sets out.

### 1.7 Screen requirements

A form's screen requirement is one section of the `screens.md` of the feature that owns the form, headed by the form's name and naming its module path in `client_code` (`docstd-feature-organisation`, section 10). The form's spec sheet is `{slug}-app1\theme\assets\docs\app1\<package path>\<FormName>.md`, without front matter, because it lives in the app.

### 1.8 Planning units

| Term | Format | Example |
|---|---|---|
| Phase | `Phase {n}: {Name}` | Phase 1: Authentication |
| Stage | `Stage {phase}.{n}: {Name}` | Stage 1.1: User Auth System |
| Task | `T{stage}-{nnn}: {Action}` | T1.1-001: Create users table |

### 1.9 Acronyms

| Acronym | Meaning |
|---|---|
| ADR | Architecture Decision Record |
| AC | Acceptance Criterion |
| CRM | Customer Relationship Management |
| DX | Developer Experience |
| FS | Functional Specification |
| GDPR | General Data Protection Regulation (EU); UK GDPR is the United Kingdom's version |
| ICO | Information Commissioner's Office, the United Kingdom's data protection regulator |
| M3 / MD3 | Material Design 3 |
| MCP | Model Context Protocol |
| MVP | Minimum Viable Product |
| NFR | Non-Functional Requirement |
| PCI DSS | Payment Card Industry Data Security Standard |
| PRD | Product Requirements Document |
| RBAC | Role-Based Access Control |
| SEO | Search Engine Optimisation |
| SMTP | Simple Mail Transfer Protocol |
| TDD | Test-Driven Development |
| TOTP | Time-Based One-Time Password |
| TTHW | Time to Hello World (time from install to first working output) |
| UAT | User Acceptance Testing |
| US | User Story |
| WSL | Windows Subsystem for Linux |

---

## Part 2 — PDLF

### 2.1 Terms

| Term | Meaning |
|---|---|
| PDLF | Project Development Lifecycle Framework |
| BFT | BODY Frame Thinking (Edward de Bono), PDLF's thinking checkpoint |
| ISA | Ideal State Artifact, a project's definition of "done" |
| ISC | Ideal State Criterion, one criterion in the ISA |
| GBrain | The memory layer of mybizz-os (PostgreSQL in WSL) |
| GStack | A library of workflow skills used by PDLF |
| Ledger | PDLF's PostgreSQL database `pdlf` |
| Module | One finished step, compiled into its module file in its phase folder in `app-factory/` |
| Gate | A hard stop where David approves a commitment before the build continues |
| Deviation | A recorded decision taken when a step cannot be done as written |
| Step Receipt | The report of a step, produced from its ledger row |

### 2.2 Locations

| Location | Path |
|---|---|
| PDLF | `C:\pdlf\` |
| Global library | `C:\dev\project-library-global\` |

### 2.3 Steps and modules

| Element | Convention | Example |
|---|---|---|
| Phase folder | `app-factory\phase-{letter}-{name}\`, lowercase kebab-case | `phase-b-discover-and-define\` |
| Step file | `{NN}-{skill-or-function-name}.md`, in its phase folder | `14-plan-ceo-review.md` |
| Build notes | `{NN}-build-notes.md` | `14-build-notes.md` |
| Decision tree | `{NN}-decision-tree.html` | `14-decision-tree.html` |
| Inserted step | nearest preceding number plus a lowercase letter | `35a-testing.md` |
| Module | `{NN}-module.md`, two digits, matching the step number, in the step's phase folder | `07-module.md` |

The skill or function name appears only in the step file's own name, never in its build notes or decision tree. Step numbers identify steps; they never state the order in which steps run (`orchestrator-run-plan.md` does that). Step 1 is the orchestrator; Steps 2 to 10 are entry points for work on existing applications; Steps 13 and 25 are not used.

### 2.4 Build records and outputs

| Artifact | Path |
|---|---|
| Step Receipt | `{docs-repo}\pdlf-outputs\{step}\{slug}-{step}-{run}-receipt.md` |
| First concept draft | `{docs-repo}\docs-local\design-doc-first-concept.md` (written once, never overwritten) |
| Working design doc | `{docs-repo}\docs-local\design-doc.md` |
| Output copy | `{docs-repo}\pdlf-outputs\{step}\{slug}-{step}-{run}-{name}.md` |

`{step}` is the step's folder name in the app factory (for example `b14`). `{run}` is `app{n}` for a whole application (`app1`, `app2` or `app3`), `mgmt` for the management app `mb-5-mgmt`, or the feature's short name for a feature or an update, so no run overwrites another run's files. The prefix is always the project slug, never a GStack-derived name. Nothing an application produces is kept in `C:\pdlf`.

### 2.5 GStack project names

GStack does not use the project slug. Each GStack skill derives a project name from the Git repository it runs in: first from its cache (keyed by the working folder), otherwise from the Git remote (`org-repo`), otherwise from the folder name. Because PDLF fixes the repository names, the derived names are fixed too:

| Skill runs in | GStack name | Native save folder |
|---|---|---|
| The documentation repository | `sassycomapp-{slug}-project-library` | `~/.gstack/projects/sassycomapp-{slug}-project-library/` |
| A code repository | `sassycomapp-{slug}-app{n}` | `~/.gstack/projects/sassycomapp-{slug}-app{n}/` |

PDLF starts its Phase B GStack skills from the documentation repository, so their GStack name is always `sassycomapp-{slug}-project-library`. Any document that gives a GStack save path names the repository it means.

**Cache rule.** GStack's cache is never reconciled with the Git remote, so a renamed or re-cloned repository can keep an old name. The cache is never edited casually. When the cached name differs from the name the remote gives, the remote's name is written into the cache, with David's permission.

## Links

- **Governs:** [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md) (the five apps); [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (form and component naming).
- **Uses:** [[[default:specifications-global/glossary]]](C:/dev/project-library-global/specifications-global/GLOSSARY.md) (business terms).
- **Topics:** documents; PDLF.
