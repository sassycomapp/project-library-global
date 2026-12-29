---
title: "cup-no-destructive-database-commands"
doc-id: "mb-d1ffb636"
updated: "2026-12-29"
type: system
aliases: ["mb-d1ffb636"]
---
# Rule: No Destructive Database Commands

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, each of the four agents and every subagent.

## What to block

Any `Bash` command that runs a database program or script (`pdlf-sql.sh`, `psql`, `sqlite3`, `gbrain`, or a script that connects to a database) with text that contains, in any letter case:

1. `DROP` of a table, database, schema, index, rule, function or role;
2. `TRUNCATE`;
3. `DELETE FROM` without `WHERE`;
4. `ALTER TABLE` with `DROP` or `DISABLE TRIGGER`.

## What stays allowed

`SELECT`, `INSERT`, `UPDATE`, and `DELETE` with `WHERE`, where no other rule blocks them. The same words in a document, a commit message or a search.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"This command would destroy data or remove a protection in the database. Stop and tell the developer."

## Proof

- **Must be refused:** `Bash`: `bash /mnt/c/mybizz/scripts/pdlf-sql.sh "DELETE FROM steps"`.
- **Must be allowed:** `Bash`: `bash /mnt/c/mybizz/scripts/pdlf-sql.sh "SELECT count(*) FROM steps"`.

## Reason

The loss is immediate and complete. The ledger's lock is made of database rules, so removing a rule there also removes the control.
