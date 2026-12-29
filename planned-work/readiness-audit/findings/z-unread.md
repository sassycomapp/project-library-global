---
title: "z-unread"
doc-id: "mb-ac2cb738"
updated: "2026-12-25"
type: record
aliases: ["mb-ac2cb738"]
---
# Readiness audit: client feature list and global Cupcake rules

Short paths. LIST = `/mnt/c/data-mybizz-mgt/business/mybizz-cs/mb-3-cs-feature-list.md`. PLG = `/mnt/c/dev/project-library-global`. SF = `PLG/shared-features/shared-f`. CS = `/mnt/c/dev/dev-mb-3-cs/mb-3-cs-project-library/features`. REG = `PLG/docs-platform/project-suite-scope/mybizz-feature-register.md`. FAIR / TIERS = `PLG/adr-global/adr-fair-use-limits.md` / `adr-tiers-model.md`. RC = `PLG/rules-cupcake-global`. DEP = `/home/dev-p/.config/cupcake/policies/opencode`. METHOD = `PLG/test-suite/ts-method.md`. CHECKS = `PLG/test-suite/ts-conformance-checks.md`.

Limits of this audit: Read tool only (no Grep or Glob), so "no feature covers" means none of the files read covers it. Cupcake governs OpenCode only (`mybizz-config-docs/cupcake/cupcake-config.md:28`), so Area 2 blocks apply to steps run in OpenCode. DEP compiled rules were read as supporting evidence.

## Area 1: feature list (INTENT = what a client is promised)

- **1 HIGH INTENT** LIST:290 "WhatsApp on the client's own WhatsApp Business account and number".
  - Evidence: SF-046/scope.md:20: channel shows only after Mybizz is a verified Meta Tech Provider. Fix: add "once Mybizz's Meta verification is complete".
- **2 HIGH INTENT** LIST:15 "AI, voice, email, accounts and hosting are all included" and :143 "Unlimited email addresses": no fair-use limit anywhere.
  - Evidence: FAIR:32-40 (500 images, 25,000 marketing / 50,000 all emails, AI and voice £16.80, 500 GB transfer) and FAIR:57 "contractual". Fix: add a "Fair use applies" line naming the limits.
- **3 MEDIUM INTENT** LIST:143-145, :155: unlimited addresses, Team Inbox, "No email account to set up" stated unconditionally.
  - Evidence: SF-018/scope.md:10, :26, :46: only in domain-mailbox mode (all domain email moves to Mybizz); forwarding mode keeps the client's own mailbox. Fix: state the two modes.
- **4 MEDIUM INTENT** LIST:16 "The client pays only the payment gateway's own fee on each payment."
  - Evidence: LIST:290-291 (Meta fees, phone plan); FAIR:40 (Cloudflare bills above 10 GB). Fix: name those costs.
- **5 MEDIUM INTENT** LIST:14 "effective at the end of the paid month".
  - Evidence: TIERS:35, :37: annual plan runs a year, ends at end of paid year, no refund. Fix: "paid month or paid year; no refund for part".
- **6 MEDIUM INTENT** LIST:12 "one flat price": Enterprise plan missing.
  - Evidence: TIERS:27 (£299 a month, £2,990 a year); REG:46 gives Mybizz-CS f-011.2. Fix: add the Enterprise line.
- **7 MEDIUM INTENT** LIST:48 "Sign-in with email and password, password reset, rate-limited sign-in and account lockout."
  - Evidence: SF-001/scope.md:47-48: every account holder, customers included, needs a second factor; Owner FIDO2 only. Fix: say so.
- **8 MEDIUM INTENT** LIST:21-22 "change or break anything"; "see exactly what their customers would receive".
  - Evidence: SF-014/scope.md:29-30, specification.md:24, :26: Vault, users, profile, domain, plan and wizard read-only; reminders and sequences not sent; "Demo" in subject; daily AI limit. Fix: soften both sentences.
- **9 MEDIUM INTENT** LIST:38 "R2 storage is connected automatically during registration".
  - Evidence: SF-003/scope.md:25: the client opens a Cloudflare account, switches R2 on, adds the domain and invites Mybizz. Fix: list those client steps.
- **10 MEDIUM INTENT** LIST:188 "marketing return on spend".
  - Evidence: SF-005/specification.md:79: revenue against sends and clicks; no spend is recorded. Fix: "marketing return per campaign and landing page".
- **11 MEDIUM INTENT** LIST:36 import "from HubSpot, Mailchimp, Acuity ... with ready-made column matching".
  - Evidence: SF-016/scope.md:29, specification.md:39: generic CSV with column mapping only. Fix: "from any CSV file, with column matching".
- **12 MEDIUM INTENT** LIST:223 "no customer name is ever sent to the AI".
  - Evidence: SF-023/specification.md:19-20, :40: spoken audio and text (with names) go to transcription and AI. Fix: "no customer name from the client's records is sent".
- **13 MEDIUM INTENT** LIST:236 "downloading the period's full books, ready to import"; :234 "a photo of every receipt".
  - Evidence: SF-035/specification.md:70 (US QuickBooks cannot import invoices), :80 (Wave needs an add-on); scope.md:24 (receipt optional). Fix: "files to import"; "optional receipt photo".
- **14 MEDIUM INTENT** LIST:8 "Every feature a client ... receives", :119 "(f-032 to f-037)": features missing.
  - Evidence: Google Calendar sync (REG:177), Stripe disputes (REG:191), consumer rights (REG:192), automatic follow-up (REG:75), data-protection request tools (SF-009/scope.md:29-34). Fix: add one line each.
- **15 LOW INTENT** LIST:74 "sends the post ... in one tap".
  - Evidence: SF-030/scope.md:20, specification.md:41-48: copies the caption and opens the share window; the client posts. Fix: "opens the share window with the caption copied".
- **16 LOW INTENT** LIST:181 portal pages omit My Quotes and My Orders.
  - Evidence: SF-025/scope.md:17; CS/mb-3-cs-f-055/specification.md:25. Fix: add both.
- **17 LOW INTENT** LIST:176 "accept the Terms and the Privacy Policy with a tick box whenever ...".
  - Evidence: SF-026/scope.md:25, :39: policies optional; no box when none published; privacy is "read", not accepted. Fix: reword.
- **18 LOW INTENT** LIST:261-262 help videos and screens follow "the language the client chose".
  - Evidence: SF-006/scope.md:28-29: each user picks a language; the business language covers website and documents. Fix: say both.
- **19 LOW INTENT** LIST:279, :281 invoice mock-up and referral kit, plan not stated.
  - Evidence: SF-013/specification.md:76, :80: annual plan only (scope.md:29 does not limit the mock-up). Fix: "On the annual plan".
- **20 LOW INTENT** LIST:17, :246 "all its data", "full export".
  - Evidence: SF-029/scope.md:17: website images are in neither backups nor exit export. Fix: state the exception.
- **21 LOW INTENT** Small mismatches: LIST:172, :215, :227, :250, :273-274.
  - Evidence: review also asked after delivered work (SF-024/scope.md:23); voice also on PC (SF-023/specification.md:14); sample data is per trade group (SF-015/scope.md:24); Vault holds client-entered keys, not every credential (SF-002/scope.md:20-21); support times are targets (SF-007/scope.md:25). Fix: match each wording.
- **22 MEDIUM technical** SF-049/scope.md:20 "In onboarding the Owner sets the mode and pledges ... one-to-one replies only".
  - Evidence: SF-003/specification.md:52: the `approval` step exists for Mybizz-FDA only, so Mybizz-CS records no pledge. Fix: add the step for the platform products, or say where the pledge is taken.
- **23 LOW technical** REG:180 "Payment at booking: in full, by deposit or on the day".
  - Evidence: SF-031/scope.md:20 and LIST:90 include invoice. Fix: add "or by invoice".

## Area 2: global Cupcake rules

- **A HIGH technical** DEP/cup-no_cross_project_filesystem_access_by_default.rego:14 "All filesystem writes require an explicit developer grant slip ... including inside the current project."
  - Evidence: deny rules :160-181, :410-421; RC/no_cross_project_filesystem_access_by_default.md:12-24 allows own-project writes. Blocks evidence writing (METHOD:95-97). Fix: recompile to the source, or change the source if every write is meant to need a grant.
- **B HIGH technical** RC/the_ai_may_never_weaken_the_controls_governing_itself.md:14 and RC/no_autonomous_installation_or_connection_of_tools.md:14 name "`opencode.json`".
  - Evidence: the live file is `~/.config/opencode/opencode.jsonc`, key `permission`. DEP ai_weaken rule :33 matches ".json" and :66 "permissions", so never fires; install rule :34 same file name. Fix: `opencode.jsonc`, `permission`.
- **C MEDIUM technical** RC/cup-block-anvil-yaml-writes.md:17 "under any circumstance"; :20-22 "ask the developer for explicit approval"; :25 "Per AGENTS.md Hard Rule 1".
  - Evidence: self-contradictory; CHECKS:69 (changed through Anvil's skills), SF-001/specification.md:14 (written by Claude); METHOD:76 needs the Users service on. Fix: match the decided rule that Claude edits the schema.
- **D MEDIUM technical** RC/no_verification_tampering.md:15 "`pytest.ini`".
  - Evidence: METHOD:24 requires `pytest.ini` copied into each app at Step 11; DEP verification rule :49-53 blocks any write. Fix: exempt first creation from the template, or the developer copies it.
- **E MEDIUM intent** RC/no_autonomous_commits_pushes_merges_releases_or_deployments.md:13-14 "unless a live commit-allowance slip exists"; :41-42 "absolutely, per explicit developer approval".
  - Evidence: `~/.config/opencode/AGENTS.md:86, :114` (no grant for Git exists); CHECKS:77. :41-42 contradicts itself. Fix: remove the allowance (or change AGENTS.md); write "block publish and deploy".
- **F MEDIUM technical** RC/no_verification_tampering.md:16-17 "unless the developer has explicitly approved that specific change in the current session" (same promise in the security-tooling, suppression, lockfile, dependency, history, build-path, install, secrets, database and governance-file rules).
  - Evidence: compiled rules cannot see chat approval (`cupcake-explainer.md:78-81`). Fix: say "blocked; the developer does it".
- **G MEDIUM technical** RC/no_bash_mediated_file_writes_without_grant.md:15-16 "an always-open shared-library folder (the same list as ...)"; :68-69.
  - Evidence: RC/no_cross_project...md:29-31 has one exemption, `/tmp`, and no library list; :14 "current working directory's project root" also differs from the business-folder definition (:17-24). Fix: copy the cross-project wording.
- **H MEDIUM technical** RC/no_cross_project_filesystem_access_by_default.md:19-20 "`{slug}-app{n}` or `{slug}-project-library`".
  - Evidence: Mgmt's app repository is `mb-5-mgmt` (`repo-organization.md:38, :81`), so it cannot write to its project library (METHOD:95). Fix: add `mb-5-mgmt`.
- **I LOW technical** RC/no_destructive_database_operations.md:23-24 "without explicit developer approval" against :35-36 "no session-context exception of any kind". Fix: delete one.
- **J LOW technical** RC/outbound_network_access_is_allowlist_only.md:13-14 "explicit, maintained network allowlist": names no file, omits the net-grant.
  - Evidence: DEP outbound rule :14, :27-39 holds `anvil.works`, not `anvil.app`; METHOD:78 tests hosted App 1 headers. Fix: name the list and net-grant; grant or add App 1's host.
- **K LOW technical** RC/no_test_tampering.md:15 "a full file delete or overwrite of that test file".
  - Evidence: METHOD:48, :51 allow approved changes and added tests; a whole-file rewrite that only adds tests is blocked by the text, and the compiled rule does not implement it. Fix: "a delete, or an overwrite that removes a test or assertion".
