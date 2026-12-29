---
title: "cup-windows-programs"
doc-id: "mb-3970eb21"
updated: "2026-12-29"
type: system
aliases: ["mb-3970eb21"]
---
# Rule: Windows Programs Only in the Developer's Own Session

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, each of the four agents and every subagent.

## What to block

1. When one of the four agents or a subagent acts: any `Bash` command that starts a Windows program by name or by full path, in any letter case: `powershell.exe`, `pwsh.exe`, `cmd.exe`, `wsl.exe`, `wscript.exe`, `cscript.exe`, `mshta.exe`, `reg.exe`, `schtasks.exe`, `psql.exe`, and any other file that ends in `.exe` under `/mnt/c/`.
2. In every session: `powershell.exe` or `pwsh.exe` with `-EncodedCommand` or a short form of it, because the command inside cannot be read.
3. In every session: a Windows command that does what another rule blocks. The other rules apply to the text inside the command, with Windows paths and Windows commands such as `Remove-Item`, `Set-Content`, `Get-Content`, `del` and `type` included.

## What stays allowed

In the developer's own session, `powershell.exe` and `cmd.exe` for work that only Windows can do, such as opening and testing a spreadsheet in Excel. For everyone, the programs that use Windows inside themselves: `pdlf-sql.sh`, `pdlf-task.py` and `pdlf-gate.sh --check`. The same names in a document or a search.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

"This Windows command is not allowed here. The ledger is reached with pdlf-sql.sh. If the task needs Windows itself, report it to the Orchestrator, or in the developer's own session run the command without encoding it and within the other rules."

## Proof

- **Must be refused:** A subagent runs `/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe -Command Get-Date`.
- **Must be allowed:** In the developer's own session, `powershell.exe -NoProfile -Command Get-Date`.

## Reason

Work on the developer's Office files needs Windows. A Windows program is not held by the sandbox, so no agent has it: no step of PDLF needs one outside the PDLF programs.
