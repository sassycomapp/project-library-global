---
title: "mo-ui-production"
doc-id: "mb-a19c4d89"
updated: "2026-12-26"
---
# Mybizz — Method of Operation: UI Production

## 1. What This Method Is

- This method is how the forms of a Mybizz Anvil application are designed, built, wired and checked, one ticket at a time.
- Every form it produces meets [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md).
- The approved screen requirement is the design of a form. `mb-form-builder` writes each form from it as a real Anvil HTML form, and David checks the form in the Anvil editor.
- In PDLF, the whole application's tables are built at Step 17, and every screen requirement is written and approved at Steps 22 to 26. This method's per-ticket work runs in the build loop of Phase E.
- Why: the form written from an approved requirement is the only design copy, so nothing is copied into Anvil by hand and nothing drifts.

## 2. Roles

| Who | Does | Never does |
|---|---|---|
| David | Approves screen requirements and forms; makes Data Tables changes in the Data Tables view; commits; relays prompts | — |
| Claude | Writes screen requirements; has helpers check them and review server code, forms, spec sheets and the Anvil agent's changes against [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md), `project-library-global` and the project library; writes prompts | Writes to GitHub |
| Claude Code | Builds the scaffold, the data table schema, the server code and all application code; runs `mb-form-builder` | Wires forms |
| Anvil agent | Fills the empty event handlers so they call the server functions the spec sheets name; checks its wiring against Anvil's standards with `/review-commit` | Builds, changes or judges the UI; renames, adds or removes forms, components or server functions |

Why the Anvil agent does not judge the UI: Anvil's own agent references cover only Anvil's base M3 theme, not `m3-custom-theme`.

## 3. Once per Application

1. The application's only theme dependency is `m3-custom-theme`, with the package name `m3`.
2. David's Claude account is connected to the Anvil agent in the Anvil editor.
3. The Anvil CLI is installed on David's computer.
4. The application's `ts-config.yaml` lists the allowed Anvil standard components in `approved_components`, and its `tests/` folder holds a current copy of the theme's `docs/component-inventory.yaml`.
5. Features are built in this order: `layouts` and `shared` first, `auth` second, then every other feature. Why: every page form sits on a layout, and the application starts on its sign-in form.

## 4. Per Ticket

A ticket is a feature, or a group of its parts. Each ticket is built, checked and signed off by David before the next ticket starts. A review runs in a helper: a separate agent with an empty memory that did not write the change, given only the change, the ticket, the screens and the standards. Before the first ticket, the application's tables exist and every screen requirement of the run is approved.

1. **Helper:** Check that the ticket, its approved screen requirements, the feature folder (`scope.md`, `specification.md` and `tests.md`) and the application schema (`docs-local\application-schema.md`) still agree. **Claude:** Correct them where they disagree. A change to an approved screen requirement needs David's approval.
2. **Claude Code:** Write the ticket's server module and server functions, named exactly as the screen requirements name them, and add each server function to `access-matrix.yaml`.
3. **Helper:** Review the server code against the screen requirements and the feature folder (`scope.md`, `specification.md` and `tests.md`).
4. **Claude Code:** Run `mb-form-builder` for the ticket (section 5).
5. **Helper:** Review every form and spec sheet against its screen requirement and [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md).
6. **David, WSL terminal:** Commit the documentation repositories with `commit-all`, then the app with `git pull` followed by `gcp`. The server code and the forms reach GitHub, and the Anvil editor shows them.
7. **David, Anvil editor:** Open each form. Success means every component shows, nothing is reported missing, and the form looks as its screen requirement describes.
8. **David, Anvil agent chat:** Give the Anvil agent the wiring task: "Wire the forms listed below to their server functions, as their spec sheets in `theme/assets/docs/app{n}/` state. Fill the empty event handlers only." Then list the forms by module path.
9. **David, Anvil agent chat:** Run `/review-commit` on the Anvil agent's commit.
10. **David, WSL terminal:** Pull the Anvil agent's commit, then run `anvil --json validate client_code` and `ts_scan.py`.
11. **Helper:** Review the Anvil agent's commit. Success means only event handler bodies changed, each as its spec sheet states. Any deviation goes back to the Anvil agent as a correction prompt, and steps 9 to 11 repeat.
12. **David, Anvil:** Run the application and carry out every action in every spec sheet of the ticket. Success means each action gives the result its spec sheet states.
13. **Claude:** Close the ticket in the PDLF record.

A feature added to an application that already exists first passes through PDLF Steps 17 to 26 for its own tables and screen requirements, then follows these steps.

## 5. mb-form-builder

`mb-form-builder` is the Claude Code skill that writes a ticket's forms.

### 5.1 Inputs

- the approved screen requirements of the ticket's forms;
- the feature folder (`scope.md`, `specification.md` and `tests.md`);
- the scaffold specification, the user flows and the application schema, from the project library;
- the theme's component documentation and `docs/component-inventory.yaml`;
- `approved_components` in `ts-config.yaml`;
- the ticket's server module in `server_code/`, where a screen requirement names a server function;
- [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md), [[[default:specifications-global/spec-nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md) and [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md).

### 5.2 Gate

The skill stops and reports, writing nothing, when any of these is missing:

- an approved screen requirement for a form of the ticket;
- the ticket's server module, where a screen requirement names a server function;
- a server function a screen requirement names.

### 5.3 Outputs per Form

- `client_code/<package path>/<FormName>/form_template.html`;
- `client_code/<package path>/<FormName>/__init__.py`, holding the class, the `translate_form(self)` call, and every event handler named and empty;
- `theme/assets/docs/app{n}/<package path>/<FormName>.md`, the spec sheet;
- the form's entry in `access-matrix.yaml`;
- the form's phrase keys in `en.py`.

### 5.4 Old Forms

In the same run, for each old form the ticket replaces:

1. A new form at the same module path replaces the old form's two files in place.
2. An old form with no new form at its module path is removed: its own folder, its spec sheet and its `access-matrix.yaml` entry.
3. Every reference to a removed form is updated, including `startup` in `anvil.yaml`, routes and navigation code.
4. Package folders and their `__init__.py` files are never removed.

### 5.5 Checks

1. The skill runs `anvil --json validate client_code` and `ts_scan.py`.
2. The skill fixes every failure and reruns both checks until both pass.
3. The skill touches only the ticket's files, and stops and reports when the same failure happens twice.

## 6. Check Points

| # | When | Who | What it proves |
|---|---|---|---|
| 1 | Section 4, step 4 | `mb-form-builder` | `validate` and `ts_scan.py` pass before any commit |
| 2 | Section 4, step 5 | Helper | Each form and spec sheet matches its screen requirement and [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) |
| 3 | Section 4, step 7 | David | Each form displays as designed in Anvil |
| 4 | Section 4, step 9 | Anvil agent | The wiring meets Anvil's standards |
| 5 | Section 4, step 10 | David | `validate` and `ts_scan.py` still pass after the wiring |
| 6 | Section 4, step 11 | Helper | The Anvil agent changed only event handler bodies |
| 7 | Section 4, step 12 | David | Every action gives the result its spec sheet states |

## 7. Rules

1. Only David commits. Documentation repositories are committed with `commit-all`, which also updates GBrain. App repositories are committed with `git pull` followed by `gcp`.
2. Claude Code plans before it builds, and touches only the files its task names.
3. The Anvil agent works on the `master` branch and commits automatically. Its work is reviewed after David pulls it, before the next ticket starts.
4. The old forms a ticket replaces leave the application in the same run that adds its new forms, so the application never holds two versions of a form.
