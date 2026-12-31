---
title: "cup-governed-memory-only"
doc-id: "mb-1b91a3a6"
updated: "2027-01-01"
type: system
aliases: ["mb-1b91a3a6"]
---
# Rule: Knowledge Enters Memory Only Through the Governor

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, Claude in a project workspace, the Librarian, the QC and every subagent.

## What to block

**Memory.**

1. Any call of a GBrain tool that changes what GBrain holds: `put_page`, `delete_page`, `restore_page`, `revert_version`, `purge_deleted_pages`, `put_raw_data`, `capture`, `add_link`, `remove_link`, `add_tag`, `remove_tag`, `add_timeline_entry`, `extract_facts`, `extract_entities`, `file_upload`, `sources_add`, `sources_remove`, `schema_apply_mutations`, `migrate_embeddings`, `takes_add`, `takes_update`, `takes_supersede`.
2. The same through `Bash`: `gbrain put`, `delete`, `import`, `link`, `unlink`, `tag`, `untag`, `capture`, `files upload` or `config set`, and `gbrain sources` with anything but `list`, `status`, `current`, `archived` and `audit`.
3. When Claude in a project workspace, the Librarian, the QC or a subagent acts: also `remember`, `forget` and `forget_fact`, as a tool or through `gbrain`.
4. A call to the memory governor at `127.0.0.1:8321` that writes, by anyone other than the Librarian or the developer's own session.

**doc-id and updated.** In every session, the Librarian's included: writing or changing the value of `doc-id` or `updated` in a document.

## What stays allowed

Every search and reading tool, within the agent rules. In the developer's own session, `remember` for the advisory facts that `mb-close-out` saves after the developer's approval. `mb-submit-memory`, by the Librarian or in the developer's own session. `sync-gbrain.sh`, as `cup-agent-duties` sets out. An author who writes a new document with its own `## Links` section. `mb-doc-check`, which writes `doc-id` and `updated` at commit.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

- **Memory:** "Knowledge reaches memory only through mb-submit-memory and the memory governor, after the developer's approval. Pass it to the Librarian."
- **doc-id and updated:** "The maps, the catalogue and the index are kept by the Librarian alone, and doc-id and updated are written only by mb-doc-check. Tell the Librarian what changed."

## Proof

- **Must be refused:** `mcp__gbrain__put_page`.
- **Must be refused:** `Bash`: `gbrain capture "x"`, or `gbrain sources remove x`.
- **Must be refused:** `Write` of a document with the line `doc-id: "mb-12345678"`.
- **Must be allowed:** `mcp__gbrain__search` in the developer's own session.
- **Must be allowed:** `Bash`: `gbrain sources list`.

## Reason

GBrain accepts anything written to it directly, true or not, and later sessions believe it. The governor checks the source, the conflicts and the risk first. A code written by hand could give two documents one identity.
