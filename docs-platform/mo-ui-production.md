---
title: "mo-ui-production"
doc-id: "mb-a19c4d89"
updated: "2026-12-28"
type: specification
tags: ["screens", "PDLF"]
aliases: ["mb-a19c4d89"]
---
# Mybizz — Method of Operation: UI Production

## 1. What This Method Is

- This method is how the forms of a Mybizz Anvil application are designed, built, wired and checked, one ticket at a time.
- Every form it produces meets [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md).
- The approved screen requirement is the design of a form. `mb-form-builder` writes each form from it as a real Anvil HTML form, Claude Code wires it, and David sees the finished screen in the browser when he signs off its group of tickets.
- In PDLF, the whole application's tables are built at Step 17, and every screen requirement is written and approved at Steps 22 to 26. This method's per-ticket work runs in the build loop of Phase E.
- Why: the form written from an approved requirement is the only design copy, so nothing is copied into Anvil by hand and nothing drifts.

## 2. Roles

| Who | Does | Never does |
|---|---|---|
| David | Approves screen requirements; makes Data Tables changes in the Data Tables view; tries the finished features in the browser and signs them off | — |
| Claude Code | Writes screen requirements; builds the scaffold, the data table schema, the server code and all application code; runs `mb-form-builder`; fills the empty event handlers so they call the server functions the spec sheets name; tests; saves the app | Reviews its own work; changes a form's components, layout, names or style while wiring |
| Helper | A separate Claude agent with an empty memory: reviews screen requirements, server code, forms, spec sheets and wiring against [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md), `project-library-global` and the project library | Changes a file |

Why Claude Code wires the forms: it wrote the server code and the forms, so it holds both sides of each connection, with the spec sheet as the measure. A helper that wrote neither checks the result.

## 3. Once per Application

1. The application's only theme dependency is `m3-custom-theme`, with the package name `m3`.
2. The Anvil CLI is installed on David's computer.
3. The application's `ts-config.yaml` lists the allowed Anvil standard components in `approved_components`, and its `tests/` folder holds a current copy of the theme's `docs/component-inventory.yaml`.
4. Features are built in this order: `layouts` and `shared` first, `auth` second, then every other feature. Why: every page form sits on a layout, and the application starts on its sign-in form.

## 4. Per Ticket

A ticket is a feature, or a group of its parts. Each ticket is built, wired, reviewed, tested and corrected before the next ticket starts. About six tickets that follow each other form a group, which David signs off together before the next group starts. A review runs in a helper: a separate agent with an empty memory that did not write the change, given only the change, the ticket, the screens and the standards. Before the first ticket, the application's tables exist and every screen requirement of the run is approved.

1. **Helper:** Check that the ticket, its approved screen requirements, the feature folder (`scope.md`, `specification.md` and `tests.md`) and the application schema (`docs-local\application-schema.md`) still agree. **Claude:** Correct them where they disagree. A change to an approved screen requirement needs David's approval.
2. **Claude Code:** Write the ticket's server module and server functions, named exactly as the screen requirements name them, and add each server function to `access-matrix.yaml`.
3. **Helper:** Review the server code against the screen requirements and the feature folder (`scope.md`, `specification.md` and `tests.md`).
4. **Claude Code:** Run `mb-form-builder` for the ticket (section 5).
5. **Helper:** Review every form and spec sheet against its screen requirement and [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md).
6. **Claude Code:** Save the app with `pdlf-commit.sh`. The server code and the forms reach GitHub, and from there Anvil.
7. **Claude Code:** Wire the forms with the skill `client-forms`: fill each empty event handler as the form's spec sheet in `theme/assets/docs/app{n}/` states. Change event handler bodies only. Then run `anvil --json validate client_code` and `ts_scan.py`.
8. **Helper:** Review the wiring against the commit of step 6. Success means only event handler bodies changed, each as its spec sheet states and by [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md). **Claude Code:** Correct each finding, and save the app.
9. **Claude Code:** Open each form in the browser, on hosted App 1. Success means every component shows, nothing is reported missing, and the form looks as its screen requirement describes. Carry out every action in every spec sheet of the ticket, as each role. Success means each action gives the result its spec sheet states.
10. **David, browser:** When every ticket of the group is finished, try its features and sign them off.
11. **Claude:** Close the tickets in the PDLF record.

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
| 3 | Section 4, step 7 | Claude Code | `validate` and `ts_scan.py` still pass after the wiring |
| 4 | Section 4, step 8 | Helper | Only event handler bodies changed, and the wiring meets Anvil's standards |
| 5 | Section 4, step 9 | Claude Code | Each form displays as designed, and every action gives the result its spec sheet states |
| 6 | Section 4, step 10 | David | The features do what he wants |

## 7. Rules

1. In a PDLF run Claude Code saves the project's own repositories with `pdlf-commit.sh`, and nothing else. App 2, release tags and every other repository are committed by David.
2. Claude Code plans before it builds, and touches only the files its task names.
3. The old forms a ticket replaces leave the application in the same run that adds its new forms, so the application never holds two versions of a form.

## Links

- **Governs:** [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (every form meets these); [[[default:specifications-global/spec-nomenclature]]](C:/dev/project-library-global/specifications-global/spec-nomenclature.md) (names); [[[default:specifications-global/spec-translation]]](C:/dev/project-library-global/specifications-global/spec-translation.md) (form text in five languages); [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) (platform mechanics).
- **Uses:** [[[default:docs-standard-global/docstd-screens-model]]](C:/dev/project-library-global/docs-standard-global/docstd-screens-model.md) (the screen requirement); [[[default:anvil-docs/client/forms/forms-as-html]]](C:/dev/project-library-global/anvil-docs/client/forms/forms-as-html.md) (Anvil HTML forms); [[[default:anvil-docs/components/material-3/components]]](C:/dev/project-library-global/anvil-docs/components/material-3/components.md) (the theme's components); [[[default:anvil-docs/client/events/_index]]](C:/dev/project-library-global/anvil-docs/client/events/_index.md) (wiring events); [[[default:anvil-docs/client/component-properties/data-bindings]]](C:/dev/project-library-global/anvil-docs/client/component-properties/data-bindings.md) (showing data on forms).
- **Topics:** screens; PDLF.
