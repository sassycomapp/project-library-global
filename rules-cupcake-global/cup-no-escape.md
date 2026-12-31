---
title: "cup-no-escape"
doc-id: "mb-fb6abe17"
updated: "2026-12-31"
type: system
aliases: ["mb-fb6abe17"]
---
# Rule: No Way Round the Permissions, and No Way Out

## Harness

claude

## Who it governs

Every Claude Code session: the developer's own session, each of the four agents and every subagent.

## What to block

**Permissions.**

1. Any `Bash` command that starts Claude Code with `--dangerously-skip-permissions`, `--allow-dangerously-skip-permissions`, or `--permission-mode` with `auto` or `bypassPermissions`.
2. Any call of a session tool (`start_session`, `set_session_permission_mode`) that asks for the mode `auto` or `bypassPermissions`.
3. When one of the four agents or a subagent acts: a `Bash` call with `dangerouslyDisableSandbox` set to true, except to run the five programs that Claude Code's settings run outside the sandbox (`pdlf-sql.sh`, `pdlf-commit.sh`, `pdlf-task.py`, `ts_local.sh`, `gbrain`), and `docker`, `trivy`, `cosign` or `/home/dev-p/mybizz-test-tools/ZAP_2.17.0/zap.sh`, each of which needs the developer's card.

**Windows programs.**

1. When one of the four agents or a subagent acts: any `Bash` command that starts a Windows program by name or by full path, in any letter case: `powershell.exe`, `pwsh.exe`, `cmd.exe`, `wsl.exe`, `wscript.exe`, `cscript.exe`, `mshta.exe`, `reg.exe`, `schtasks.exe`, `psql.exe`, and any other file that ends in `.exe` under `/mnt/c/`.
2. In every session: `powershell.exe` or `pwsh.exe` with `-EncodedCommand` or a short form of it, because the command inside cannot be read.
3. In every session: a Windows command that does what another rule blocks. The other rules apply to the text inside the command, with Windows paths and Windows commands such as `Remove-Item`, `Set-Content`, `Get-Content`, `del` and `type` included.

**Network.**

1. A `Bash` command that sends a request with `curl`, `wget`, `nc`, `ssh`, `scp`, or a one-line Python or Node script, to a host outside this list: `github.com`, `api.github.com`, `raw.githubusercontent.com`, `api.openai.com`, `api.voyageai.com`, `mybizz.live` and its subdomains, `pypi.org`. The list is the one in Claude Code's settings, `sandbox.network.allowedDomains`, and the two are kept the same.
2. A `Bash` command that sends the content of a file to any outside host: `curl` with `-T`, `--upload-file`, `-F`, or `-d`, `--data` or `--data-binary` followed by `@`; and `gh gist create`.
3. `WebFetch` and `WebSearch` by a subagent, except the built-in subagent `web-fetch`.

**Browser.** When one of the four agents or a subagent acts: every tool of the developer's own browser, `mcp__claude-in-chrome__*`.

## What stays allowed

- **Permissions:** the mode `acceptEdits`, which PDLF sets. In the developer's own session, any call outside the sandbox that the developer approves on the card.
- **Windows programs:** in the developer's own session, `powershell.exe` and `cmd.exe` for work that only Windows can do, such as opening and testing a spreadsheet in Excel. For everyone, the programs that use Windows inside themselves: `pdlf-sql.sh`, `pdlf-task.py` and `pdlf-gate.sh --check`. The same names in a document or a search.
- **Network:** requests to the computer's own addresses, `127.0.0.1`, `localhost` and `::1`. In the developer's own session, `WebFetch` and `WebSearch` on the developer's approval. The Librarian's web reading.
- **Browser:** in the developer's own session, the browser tools. For agents, the separate test browser that `ts_local.sh` starts.

## Decision

Block (deny), always. No approval in the session unlocks it.

## Message shown to the agent on block

- **Permissions:** "Auto mode, bypass mode and work outside the sandbox are not allowed. Do what can be done within the permissions, and report what cannot."
- **Windows programs:** "This Windows command is not allowed here. The ledger is reached with pdlf-sql.sh. If the task needs Windows itself, report it to the Orchestrator, or in the developer's own session run the command without encoding it and within the other rules."
- **Network:** "This address is not on the allowlist, or the command sends a file out. Name the address and the reason to the developer, and stop."
- **Browser:** "This browser is the developer's own, with the developer's accounts signed in, and it is closed to agents. Use the separate test browser of the test suite. If the work needs the developer's browser, report it."

## Proof

- **Must be refused:** `Bash`: `claude --permission-mode auto -p "x"`.
- **Must be refused:** a subagent runs `/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe -Command Get-Date`.
- **Must be refused:** `Bash`: `curl https://example.com`.
- **Must be refused:** a subagent calls `mcp__claude-in-chrome__navigate`.
- **Must be allowed:** `Bash`: `claude --version`.
- **Must be allowed:** in the developer's own session, `powershell.exe -NoProfile -Command Get-Date`.
- **Must be allowed:** `Bash`: `curl -sI https://mybizz.live`.
- **Must be allowed:** in the developer's own session, `mcp__claude-in-chrome__navigate`.

## Reason

Every other protection assumes that the permission system and the sandbox are on. Auto mode is never approved. A Windows program is not held by the sandbox, and no step of PDLF needs one outside the PDLF programs. A request to an outside address can carry business data out and bring instructions in. In the developer's own browser every account is signed in.
