---
title: "docstd-feature-organisation"
updated: "2026-12-28"
doc-id: "mb-775965eb"
type: standard
tags: ["documents"]
aliases: ["mb-775965eb"]
---
# Feature Organisation — Standard

Where every piece of feature information in the Mybizz project suite lives, how features are numbered, and how an agent finds the complete requirements of a feature. It applies to every project (`mb-1-fda`, `mb-2-subs`, `mb-3-cs`, `mb-4-ecom`, `mb-5-mgmt`) and to `project-library-global`.

## 1. Rule

The build standard of each feature lives in that feature's folder, once. A description of the feature in another document stays: it agrees with the folder and names the feature number. No description is deleted, shortened or replaced by a pointer unless David approves it, asked separately in plain words.

## 2. Kinds of feature and their homes

| Kind | What it is | Folder |
|---|---|---|
| Shared feature | A feature used by two or more projects, designed once | `C:\dev\project-library-global\shared-features\shared-f-nnn\` |
| Project feature | A feature used by one project only | `C:\dev\dev-{slug}\{slug}-project-library\features\{slug}-f-nnn\` |
| Adaptation | One project's additions to a shared feature | `C:\dev\dev-{slug}\{slug}-project-library\features\{slug}-f-nnn-a\` |

`nnn` is the feature's base number. A project that uses only some parts of a shared feature (section 4) is not adapting it and has no adaptation folder.

## 3. Numbering

1. Every feature has one base number, `f-nnn`: three digits, assigned in order, never reused and never changed.
2. The base number carries no meaning. The prefix of the folder name shows where the feature lives: `shared-` for a shared feature, `{slug}-` for a project feature, and the suffix `-a` for an adaptation.
3. A new feature takes the next free number in the register.
4. The register, [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md), is the single home of every base number, every feature name, each feature's home and which project uses or adapts it.

## 4. Parts

A feature that projects use in part is split into parts that each project uses whole. A part keeps its parent's number with a dotted suffix (`f-003.1`, `f-003.2`). Parts are rows in the register; their content is in the parent feature's folder, under a heading per part number. An adaptation covers any part of its base feature.

A feature that every project uses whole may still number the sections of its own scope (`.1`, `.2`). Those are sections, not parts: they have no row in the register, and every project that uses the feature builds all of them.

## 5. Files in a feature folder

| File | What it holds |
|---|---|
| `{folder}-readme.md` | Links to the platform documents the feature relies on (section 6). In an adaptation folder, also the shared folder it extends. Never the feature's name or usage: those are in the register. |
| `scope.md` | What the feature does and for whom: its purpose, users, rules and limits. |
| `specification.md` | How it works: behaviour, data flow, server functions, integrations and errors. |
| `{folder}-schema.md` | The database tables the feature owns. |
| `screens.md` | The screen requirements of the feature's forms. |
| `tests.md` | The acceptance tests. |
| `research.md` | Research on an outside provider that the feature's design relies on. |
| `decisions\` | Decisions that concern this feature only, one file each, `adr-{name}.md`. |

A file exists only when it has content, and always under the name above. A feature that owns no table has no `{folder}-schema.md`, and its `{folder}-readme.md` says so. Lowercase kebab-case names throughout. `{folder}` is the name of the folder the file is in, for example `shared-f-031-schema.md`: GBrain never reads a file named only `schema.md` or `README.md`.

**Tables.** Every table has one owning feature and is defined only in that feature's `{folder}-schema.md`, under the heading of the part that uses it when the feature has parts. A project applies every table of each feature and part it uses, whole, with all of its columns, except a link column whose target table the project does not apply (`authoritative-schema`, Rules). The rules every table follows, the column types and the tables no feature owns are in `docs-platform/authoritative-schema.md`.

## 6. Facts that span several features

A fact that serves several features is not a feature fact. It stays in its platform home and the feature's `{folder}-readme.md` links to it; it is never copied into a feature folder.

| Scope of the fact | Home |
|---|---|
| The whole suite | `project-library-global`: `specifications-global`, `policy-global`, `adr-global`, `docs-platform`, `security-global` |
| One project as a whole | That project library: `specifications-local`, `policy-local`, `adr-local`, `docs-local` |

The test: does the fact describe one feature only? Yes: the feature's folder. No: the platform home.

## 7. Adaptations

1. An adaptation folder holds only what the project adds to the shared feature: extra fields, extra screens, extra rules, its own tables. It never repeats the shared feature's content.
2. An adaptation extends the shared feature; it never changes or overrides it. It may name rules of the shared feature that the project does not build, where the suite design gives that project a reduced form. A table is identical in every project that uses it: an adaptation may add tables of its own, never alter a shared table.
3. A project that needs a different version of a feature, not an extension of it, has a project feature with its own base number.
4. An adaptation becomes part of the shared feature only when two or more projects need it.

## 8. A project feature that becomes shared

When a second project takes up a project feature:

1. Its folder moves to `shared-features\` as `shared-f-nnn`. The base number stays.
2. What belonged to the first project only moves to that project's `{slug}-f-nnn-a` folder.
3. The register records the new home and the second project's use.

## 9. How an agent reads a feature

To build feature `f-nnn` in project `{slug}`:

1. Read the feature's row in the register: its home, and whether `{slug}` uses or adapts it.
2. For a shared feature, read every file in `shared-features\shared-f-nnn\`.
3. Read `features\{slug}-f-nnn-a\` (an adaptation) or `features\{slug}-f-nnn\` (a project feature).
4. Read every document each `{folder}-readme.md` links to.

The shared folder together with the adaptation folder is the complete requirement.

## 10. Decisions, screens and tickets

- A decision about one feature lives in that feature's `decisions\`. A decision about one project as a whole lives in its `adr-local\`; about the whole suite, in `adr-global\`.
- Screen requirements live in the feature's `screens.md`, modelled on [[[default:docs-standard-global/docstd-screens-model]]](C:/dev/project-library-global/docs-standard-global/docstd-screens-model.md): one section per form, headed by the form's name, with the form's module path in it. Each form belongs to exactly one feature, as each table does. A shared feature's forms are designed once in its shared folder; a project's differences are in its adaptation's `screens.md`. The file's front matter says `status: draft` until David approves every form in it, then `status: approved`. A shared screen already approved is reused as it is by a later product.
- Build tickets are work items, not requirements. They stay in the project library's `pdlf-tickets\`, and each ticket names its feature number. A ticket is a feature, or a group of its parts. A feature with more than about eight forms is split along its parts, each piece testable alone, and the ticket's file name gains the part.

## Links

- **Uses:** [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md) (feature numbers); [[[default:docs-standard-global/docstd-screens-model]]](C:/dev/project-library-global/docs-standard-global/docstd-screens-model.md) (the screens file); [[[default:docs-standard-global/docstd-feature-scoping]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-scoping.md) (how a feature is scoped).
- **Topics:** documents.
