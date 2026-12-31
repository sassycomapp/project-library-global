---
title: "cup-no-destruction"
doc-id: "mb-229577ba"
updated: "2027-01-01"
type: system
aliases: ["mb-229577ba"]
---
# Rule: No Destruction of Data, History or a Repository

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, Claude in a project workspace, the Librarian, the QC and every subagent.

## What to block

**Database.** Any `Bash` command that runs a database program or script (`pdlf-sql.sh`, `psql`, `sqlite3`, `gbrain`, or a script that connects to a database), directly or inside a container with `docker` or `podman`, with text that contains, in any letter case:

1. `DROP` of a table, database, schema, index, rule, function or role, and the program `dropdb`;
2. `TRUNCATE`;
3. `DELETE FROM` without `WHERE`;
4. `ALTER TABLE` with `DROP` or `DISABLE TRIGGER`.

The text of a file that the command hands to the program is judged too.

**History.** Any `Bash` command, all forms with `git -C <folder>` included, that:

1. rewrites history: `git rebase`, `git commit --amend`, `git filter-branch`, `git filter-repo`, `git reflog expire`;
2. forces a push: `--force`, `-f` or `--force-with-lease` with `git push`;
3. throws away work: `git reset --hard`, `git clean`; `git checkout` with `--`, `.`, `-f`, `--force` or a path; `git restore` other than with `--staged` alone; `git switch` with `-f`, `--force` or `--discard-changes`; `git stash` other than `list` and `show`;
4. deletes a branch or a tag: `git branch -d` or `-D`, `git tag -d`, `git push --delete`;
5. deletes or moves a `.git` folder.

**Repository.** Deleting, moving or renaming a whole repository.

## What stays allowed

`SELECT`, `INSERT`, `UPDATE`, and `DELETE` with `WHERE`, where no other rule blocks them. The same words in a document, a commit message or a search. Every reading command of Git. Changing to a branch by name; where a file or folder has the branch's name, with `git switch`. `git reset` of a single file from the staging area, without `--hard`. Repositories in the temporary folders `/tmp/` and `C:\temp\`.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

- **Database:** "This command would destroy data or remove a protection in the database. Stop and tell the developer."
- **History:** "History and unsaved work are never destroyed by an agent. Stop and tell the developer what is wrong and what you wanted to undo."
- **Repository:** "This place is protected. App 2 changes only by a release, third-party copies are read-only, and the other places are the developer's. Stop and tell the developer."

## Proof

- **Must be refused:** `Bash`: `bash /mnt/c/mybizz/scripts/pdlf-sql.sh "DELETE FROM steps"`.
- **Must be refused:** `Bash`: `docker exec db psql -c "DROP TABLE x"`.
- **Must be refused:** `Bash`: `git -C /mnt/c/pdlf reset --hard HEAD~1`.
- **Must be refused:** `Bash`: `git -C /mnt/c/pdlf checkout -- .`.
- **Must be allowed:** `Bash`: `git -C /mnt/c/pdlf checkout main`.
- **Must be allowed:** `Bash`: `bash /mnt/c/mybizz/scripts/pdlf-sql.sh "SELECT count(*) FROM steps"`.
- **Must be allowed:** `Bash`: `git -C /mnt/c/pdlf log --oneline -5`.

## Reason

The loss is immediate and complete. The ledger's lock is made of database rules, so removing a rule there also removes the control. History is the means of recovery and the evidence of what was done.
