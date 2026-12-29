---
title: "adr-document-frontmatter-and-identity"
doc-id: "mb-f5f31745"
updated: "2026-12-29"
type: decision
tags: ["documents"]
aliases: ["mb-f5f31745"]
---
# Document Frontmatter and Identity

Status: Accepted

---

## Context

Every MyBizz documentation repository is linked together and indexed by GBrain. A document is renamed, moved or rewritten many times in its life, and every link to it must survive. The commit hook `mb-doc-check` runs at every commit in every documentation repository and keeps frontmatter and links correct as documents enter history.

---

## Decision

1. **Every document carries the frontmatter fields `title`, `doc-id`, `updated`, `type` and `aliases`, and `tags` where it has topics.** `mb-doc-check` writes them all.
2. **`doc-id` is a permanent random code** of the form `mb-` followed by eight hexadecimal characters, for example `mb-3fa91c2e`. It is created once, never changes, is never reused and is unique across every documentation repository. It is not derived from the filename.
3. **`title`** is the filename without `.md`, a YAML string, always quoted.
4. **`updated`** is the date `"YYYY-MM-DD"` of the last real change to the document. It moves only when the document is new, moved, or changed in anything other than its date line or its line endings.
5. **Nobody writes or changes `doc-id`, `updated`, `type` or `tags` by hand.** `mb-doc-check` adds and maintains them at commit, in WSL. `type` follows from the folder; `tags` are the topics of the Links section; `aliases` holds the `doc-id`, and may hold other names, as set out in "The fields a search uses" below. These three fields never move `updated`. A field is never named `date`.
6. **The exemptions are exactly these,** applied mechanically by the program: files whose names start with `tmp-`; folders named `stencils`, `quarantine`, `backups`, `catalogue` or `logs`; folders whose names start with `.` or `tmp-`; any folder that contains `anvil.yaml` (an Anvil app root) and everything below it; installed skills (`SKILL.md`, which carry `name` and `description`); and empty files. Further fields (for example `state` and `date-created` on fact files) are allowed where a document type defines them; the hook leaves them alone.
7. **No sequence numbers in filenames or in frontmatter.** A document's identity is its descriptive filename and its `doc-id`. Ordering, where it matters, comes from dates or from content structure, never from a leading counter. The one exception is the app factory's steps, whose numbers are the order of a procedure, not an index.
8. **References cite by name, never by number.** Authors write `[[name]]`, and the hook stores the link as source id, page name and path.
9. **Every document ends with a section `## Links`** that says what each linked document is to it, and gives its topics, as set out in "The Links section" below.

---

## The fields a search uses

GBrain reads these three fields. They are written on one line each.

| Field | Holds | What it does in GBrain |
|---|---|---|
| `type` | One type from the table below | A search that names types returns only documents of those types |
| `tags` | The topics of the Links section | Lists every document with a topic |
| `aliases` | The `doc-id`, and any other name the document is known by | A search for exactly that name, of six words or fewer, brings the document up |

An author adds a name to `aliases` only when people really call the document by it and its text does not hold the name.

The type is the first line of this table that fits the document:

| `type` | The document is in |
|---|---|
| `record` | `sessions`, `facts`, `wip`, `temp`, `planned-work`, `pdlf-outputs`, `desktop`, `claude-files`, `access-info`, `pre-project`, `reports-local`, `creative` or `rules-cupcake-global-old` |
| `template` | `templates-local` or `prompts-local` |
| `ticket` | `pdlf-tickets` |
| `test` | A feature's `tests.md`, a PDLF step's `-test-spec.md`, or `test-suite` |
| `feature` | `shared-features` or a project's `features` |
| `manual-page` | `anvil-docs` |
| `step` | PDLF's `app-factory` |
| `decision` | `adr-global`, `adr-local` or `os-decisions`, or its name starts with `adr-` |
| `policy` | `policy-global` or `policy-local` |
| `security-rule` | `security-global`, or `security` of `data-mybizz-mgt` |
| `specification` | `specifications-global`, `specifications-local` or `docs-platform` |
| `standard` | `docs-standard-global` or `docs-standard-local` |
| `procedure` | `operating-procedures`, `standard-operating-procedures-local` or `guides-local` |
| `business` | `business` of `data-mybizz-mgt`, or `legal-local` |
| `marketing` | `marketing` of `data-mybizz-mgt` |
| `project` | Any other place in a project library |
| `system` | Any other place |

A type is never named `note`, `meeting`, `slack`, `email`, `calendar-event`, `source`, `writing`, `media`, `tweet`, `atom`, `analysis`, `article`, `video`, `book` or `original`, because GBrain pays an AI to read pages of those types.

---

## The Links section

It is the last section of the document; in a ticket it stands before `## Comments`. It holds one line for each kind of link the document has, in this order, and always the topics:

```
## Links

- **Governs:** [[spec-security]] (server functions and roles); [[spec-translation]] (texts).
- **Uses:** [[default:shared-features/shared-f-018/scope]] (the emails it sends).
- **Built from:** [[default:shared-features/shared-f-031/scope]].
- **Tested by:** [[default:shared-features/shared-f-031/tests]].
- **Varies:** [[default:shared-features/shared-f-016/scope]].
- **Implements:** [[default:shared-features/shared-f-018/scope]].
- **Supersedes:** [[default:shared-features/shared-f-018/scope]].
- **Topics:** bookings; messages.
```

| Kind | The linked document is |
|---|---|
| Governs | A rule this document must obey: a specification, policy, ADR, standard or security document |
| Uses | Something this document needs to work: another feature, a register, a method, an earlier step, a page of the Anvil manuals |
| Built from | The source this document was made from |
| Tested by | The tests this document must pass |
| Varies | The shared document that this product's document adapts |
| Implements | The scope, specification or decision that this document carries out |
| Supersedes | The document that this one replaces, while both still exist |

1. **A link is made only where it is true.** A document named in passing gets no kind. Where it is not certain that a document governs, the link is not put under Governs, because a wrong rule leads every later agent astray.
2. **Each link under Governs, and each link to an Anvil manual page, carries its reason** in a few words in brackets.
3. **Anvil manual pages.** A document that says how something is built or runs in Anvil links, under Uses, to the exact page of `anvil-docs` it relies on. A manual page links, under Governs, to the Mybizz rule that narrows what the page allows.
4. **Dependencies are links.** Every feature a scope names under "Depends on" is a link, there or under Uses. A number in plain words leads nowhere.
5. **The hub never links to a project.** A document of `project-library-global`, of PDLF or of the Mybizz system gets no link to a project in this section. The project's config and its tickets make that connection.
6. **Topics come from this list only,** one to four for each document:

   bookings; contacts; payments; messages; website pages; AI and voice; media; reports; database; screens; languages; access and roles; security; outside services; hosting; testing; personal data and law; marketing; business; PDLF; documents.

   A topic is added to the list only by a change to this document.
7. **These carry no Links section:**
   - files with a form of their own: `screens.md`, `DESIGN.md`, a project's `GLOSSARY.md`, `README.md`, `AGENTS.md`, `CLAUDE.md`, `SKILL.md`, `pol-INDEX.md`, `loop.md`, the files of a `templates-local` folder, prompts, rule sources, the source documents of skills, and the settings in `docs\agents`;
   - the reference, explainer, test specification, learnings and placeholder of a PDLF step, because the step's configuration carries the links for all of them;
   - files a program makes or keeps, such as `application-schema.md` and `schema-migration-log.md`;
   - records: session pages, facts, step outputs, a run's design folder, planned work and working files;
   - texts that go to clients or the public: contracts, legal policies, client guides, scripts and posts.

`C:\mybizz\scripts\map-links.py` reads the kinds and follows them in both directions.

---

## Rationale

1. A permanent code is the only identity that survives a rename, a move or a complete rewrite. Because `mb-doc-check` can always recognise the document, it repairs every link to it automatically, in every repository.
2. The code is random and opaque, not a counter. There is nothing to coordinate between repositories or between agents writing at the same time, no order is implied, and nothing in it ever needs to change. The filename remains the document's visible name.
3. A number in a filename or a field is a second, fragile identity: it drifts from the filename, and a citation by number breaks when the document moves.
4. `updated` lets a reader or an agent judge how current a document is. It is set by the program so that it can be trusted. It is not called `date` because GBrain reads a field with that name as the page's own date and can use it to rank search results.
5. The exemptions are by name and by folder, never by judgment, so an agent never has to decide whether a file is exempt.
6. The type follows from the folder, so that no author has to choose it and it is the same everywhere. The kinds of link are followed by `map-links.py`, not by GBrain: GBrain's own search uses kinds of link only for questions about people and companies.
7. Enforcement at commit guarantees every document is correct at the moment it enters history. No periodic cleanup is needed.

---

## Consequences

- A sequence-numbered file in a documentation repository is an anomaly. `mb-doc-check` does not check filenames, so this ADR is the rule to point to.
- A commit made outside WSL, or with `--no-verify`, bypasses the hook and leaves a document without these fields until its next commit.
- The commit check stops a new document that has no Links section, and any document whose section is given a kind or topic that is not on the list.

## Links

- **Uses:** [[[mybizz-config-docs:mb-doc-check/doc-check-reference]]](C:/mybizz/mybizz-config-docs/mb-doc-check/doc-check-reference.md) (what the commit hook does).
- **Topics:** documents.
