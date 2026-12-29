---
title: "cup-governed-memory-only"
doc-id: "mb-1b91a3a6"
updated: "2026-12-29"
type: system
aliases: ["mb-1b91a3a6"]
---
# Rule: Knowledge Enters Memory Only Through the Governor

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, each of the four agents and every subagent.

## What to block

1. Any call of a GBrain tool that changes what GBrain holds: `put_page`, `delete_page`, `restore_page`, `revert_version`, `purge_deleted_pages`, `put_raw_data`, `capture`, `add_link`, `remove_link`, `add_tag`, `remove_tag`, `add_timeline_entry`, `extract_facts`, `extract_entities`, `file_upload`, `sources_add`, `sources_remove`, `schema_apply_mutations`, `migrate_embeddings`, `takes_add`, `takes_update`, `takes_supersede`.
2. The same through `Bash`: `gbrain put`, `delete`, `import`, `link`, `unlink`, `tag`, `untag`, `files upload` or `config set`.
3. When one of the four agents or a subagent acts: also `remember`, `forget` and `forget_fact`, as a tool or through `gbrain`.
4. A call to the memory governor at `127.0.0.1:8321` that writes, by anyone other than the Librarian or the developer's own session.

## What stays allowed

Every search and reading tool, within the agent rules. In the developer's own session, `remember` for the advisory facts that `mb-close-out` saves after the developer's approval. `mb-submit-memory`, by the Librarian or in the developer's own session. `sync-gbrain.sh`, as `cup-knowledge-graph-upkeep` sets out.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"Knowledge reaches memory only through mb-submit-memory and the memory governor, after the developer's approval. Pass it to the Librarian."

## Proof

- **Must be refused:** `mcp__gbrain__put_page`.
- **Must be allowed:** `mcp__gbrain__search` in the developer's own session.

## Reason

GBrain accepts anything written to it directly, true or not, and later sessions believe it. The governor checks the source, the conflicts and the risk first.
