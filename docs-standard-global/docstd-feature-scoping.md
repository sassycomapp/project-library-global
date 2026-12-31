---
title: "docstd-feature-scoping"
updated: "2026-12-31"
doc-id: "mb-cee2b60a"
type: standard
tags: ["documents", "PDLF"]
aliases: ["mb-cee2b60a"]
---
# Feature Scoping — Standard

How one feature is scoped: what is read, what is written, in what order, and when the feature counts as scoped. It applies to every shared feature, project feature and adaptation, in every project. Where each piece of information lives is set by [[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md); this standard sets how the feature folder is filled.

## 1. Rule

One feature is scoped at a time, in one session, from the documents and from David's answers, never from assumption. A feature is scoped when it passes the done test in section 6. The `plan-feature` command runs this procedure.

## 2. What scoping writes, and what it leaves to PDLF

| File | Written by scoping | Notes |
|---|---|---|
| `{folder}-readme.md` | Yes | Links to every platform document the feature relies on |
| `scope.md` | Yes | Section 4.1 |
| `specification.md` | Yes | Section 4.2 |
| `{folder}-schema.md` | When the feature owns a table or registers a setting | Section 4.3; the schema is complete before any product is built. A feature without one says in its `{folder}-readme.md` that it owns no table |
| `tests.md` | Yes | Section 4.4; the shared acceptance tests |
| `research.md` | When the feature relies on an outside provider | Section 4.5 |
| `decisions\` | When a decision concerns this feature only | Section 4.6 |
| `screens.md` | No | Written by PDLF Step 22, with the product's design system from Step 20. The first product build that uses a shared feature writes the shared `screens.md`; a later build reads it and writes only its adaptation's screens. |

Build tickets are written by PDLF Step 19, never by scoping.

A feature that enters PDLF unscoped is scoped by PDLF Step 15. Step 12 asks which products use it, which settles its home. Once the plan is reviewed, Step 15 gives the feature its row and number in the feature register and writes `{folder}-readme.md`, `scope.md`, `specification.md` and `tests.md` from the reviewed plan, to section 4; Step 17 writes `{folder}-schema.md`. Where the folder already exists, Step 15 only corrects it to agree with the plan. David approves the folder with the plan.

## 3. Steps

1. **Open.** Mark the feature `in progress` in the operation record, `planned-work\scoping-operation.md` in `project-library-global`.
2. **Gather.** Search GBrain across every source for the feature number, its parts and its name. Then read, at their source:
   1. the feature's row and parts in [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md), and which products use or adapt it;
   2. every file already in the feature folder and in any adaptation folder, and every document their `{folder}-readme.md` files link to;
   3. the concept and architecture reference of every product that uses the feature, for what each says about it;
   4. the fixed rules in [[[default:docs-platform/project-suite-scope/mybizz-suite-redesign-brief]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-redesign-brief.md) and the answers already given in [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md);
   5. the features this one depends on, by their register numbers.
3. **List conflicts and gaps.** Every disagreement between documents, every fact that has a second copy outside the feature folder, and every point the documents leave open.
4. **Research, then ask.** Before any conflict or question goes to David, it is researched: GBrain `search`, never `query`, across all sources, then the canonical files they point to, the suite decisions and the suite corrections. Every technical point, and every point the documents already settle, is decided by Claude and stated in the change list. A question that reaches David states what was searched, what was found, and why the documents do not settle it; a question without that evidence breaks this rule. Put every point still open after that research to David in one numbered batch, each with Claude's recommended answer and its reason. Record each answer in [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md). A technical point is decided by Claude and stated in the change list.
5. **Draft** the files of section 2 in `C:\temp\scoping-drafts\f-nnn\`, in the order of section 4, so David can read them before anything is written.
6. **Adaptations.** For each product that needs more than the shared feature gives, draft its `{slug}-f-nnn-a\` folder with only the difference ([[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md) section 7).
7. **Check second copies.** Check every description of the feature in other documents against the feature folder, and correct only what is wrong. Where the difference is about intent, ask David which is right. No description is deleted, shortened or replaced by a pointer without David's separate approval, asked in plain words. A fact that serves several features stays in its platform home and is linked from `{folder}-readme.md`.
8. **Approve.** Present one change list to David: every file and the exact change in each. Write nothing until it is approved.
9. **Write** the approved changes, then run `mb-doc-check.py check` in every repository changed. Fix every broken link.
10. **Close.** Check the done test (section 6). Mark the feature `scoped` in the operation record and rewrite its "Current position and next action".

## 4. Content of each file

### 4.1 scope.md

1. **Purpose:** what the feature does, for which party, in one paragraph. Party names as the glossary sets them: client, Owner, Manager, Admin, Staff, Customer, Visitor, provider.
2. **Parts:** one heading per part number, with what the part adds and which products use it.
3. **Rules:** every business rule, numbered, each stated once.
4. **Limits:** what the feature does not do, so no build adds it.
5. **Depends on:** the features this one needs, each a link to that feature's `scope.md`, with what it is needed for.

### 4.2 specification.md

1. **Behaviour:** what happens, step by step, for each part, including every state a record passes through.
2. **Server functions:** name, the roles allowed to call it, inputs, result and errors.
3. **Data flow:** which tables are read and written, by name.
4. **Integrations:** each outside provider, what is sent and received, and what happens when it fails.
5. **Security:** the role scope, the actions that need a fresh second factor, what is audited, and any payment or administration path held to Level 3 controls (`ts-method.md` section 1).
6. **Text and languages:** messages and notifications the feature sends, in the five languages.

### 4.3 {folder}-schema.md

Every table the feature owns, whole, under its part heading when the feature has parts, following the rules and column types of `authoritative-schema.md`. A table needed by two features belongs to the one that creates its rows; the other names it by its owner's number.

### 4.4 tests.md

One numbered acceptance test per rule and behaviour, `f-nnn-AT-nn`: the starting state, the action and the result that passes, the rule of `scope.md` it proves, and the test suite group that runs it (`LG`, `IN`, `SC`, `BR` or `DM` of `ts-catalogue.md`). The tests are shared by every product that uses the feature; an adaptation adds its own.

### 4.5 research.md

The facts about the outside provider that the design relies on, each with its source and the date it was checked at the source. Research outside the PC is done only with David's agreement.

### 4.6 decisions\

One file per decision that concerns this feature only, `adr-{name}.md`, with the sections Status, Context, Decision and Consequences.

### 4.7 Links

Every file of section 4 except `screens.md` ends with its Links section, as [[[default:adr-global/adr-document-frontmatter-and-identity]]](C:/dev/project-library-global/adr-global/adr-document-frontmatter-and-identity.md) sets out.

## 5. Project features

A project feature is scoped by the same steps in its project library's `features\{slug}-f-nnn\`, after the shared features it depends on are scoped. If a second product needs it while it is scoped, it becomes a shared feature first ([[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md) section 8).

## 6. Done test

A feature is scoped when:

1. `scope.md`, `specification.md`, `tests.md` and `{folder}-readme.md` exist and hold every section of section 4, and `{folder}-schema.md` exists when the feature owns a table; an adaptation folder has `scope.md`, `tests.md` and `{folder}-readme.md`, and the other files when the adaptation adds to them;
2. every rule in `scope.md` has at least one acceptance test;
3. every table the feature reads or writes is owned by this feature or named by its owner's number;
4. every product that uses the feature is served by the shared folder, or by the shared folder and its adaptation;
5. every description of the feature in another document agrees with the feature folder and names the feature number;
6. no question of intent is open, and every answer is in [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md);
7. `mb-doc-check.py check` reports no broken link in any changed repository.

## Links

- **Governs:** [[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md) (where each fact lives).
- **Uses:** [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md) (the feature's row and number); [[[default:docs-platform/project-suite-scope/mybizz-suite-decisions]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-suite-decisions.md) (David's answers); [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (rules for the schema file); [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) (test groups).
- **Topics:** documents; PDLF.
