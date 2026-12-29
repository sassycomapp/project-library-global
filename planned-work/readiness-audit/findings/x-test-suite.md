---
title: "x-test-suite"
doc-id: "mb-01d8e630"
updated: "2026-12-24"
type: record
aliases: ["mb-01d8e630"]
---
# Findings: test-suite

Paths: `TS` = /mnt/c/dev/project-library-global/test-suite; `PLG` = /mnt/c/dev/project-library-global. Findings come from reading only. No script or test was run.

Totals: 10 high, 13 medium, 10 low.

## HIGH

### TS/tools/ts_scan.py — test ST-15 does not exist in the scanner
- Kind: missing
- Severity: high
- Evidence: `ts-catalogue.md:49` "Run by `tools\ts_scan.py`, except ST-01 and ST-13"; `:66` "ST-15 | Financial tables depend on nothing above them"; `ts-conformance-checks.md:46` "Common financial tables never link to trade tables | … | ST-15". `ts_scan.py:1080-1084` runs no such check and no `Result("ST-15", …)` exists (the method named `st15`, line 522, reports ST-06). A schema with `invoice.booking_id → bookings` passes. The current `mb-3-cs-app1/anvil.yaml` has that link and nothing would report it.
- Right side: catalogue, and `adr-strict-one-way-schema-dependency`. Technical.
- Smallest correction: add before `    # -- UI scans` (line 840):
```python
    def st_ledger(self):
        r = Result("ST-15", "Financial tables depend on nothing above them")
        common = {"exchange_rates", "invoice", "invoice_items", "credit_notes", "credit_note_items",
                  "payments", "webhook_log", "financial_audit_log"}
        trade = {"bookings", "sales_orders", "order_items", "work_orders", "packages", "customer_packages",
                 "carts", "gift_cards"}
        for name, t in self.tables().items():
            for c in (t.get("columns", []) or []) if name in common else []:
                if c.get("target") in trade:
                    r.findings.append(Finding("anvil.yaml", 0, f"'{name}.{c.get('name')}' links to '{c.get('target')}'"))
        self.add(r)
```
and in `run()`: `self.dd_scans, self.ui_scans,` → `self.dd_scans, self.st_ledger, self.ui_scans,`

### TS/templates/ts-config.yaml, TS/tools/ts_local.sh — the local runtime cannot start from the template
- Kind: missing
- Severity: high
- Evidence: `ts_local.sh:106-107` "GitHub addresses come from the app's tests/ts-config.yaml (dependency_sources)"; `:133-136` a dependency with no URL is only warned and skipped. The template (57 lines) has no `dependency_sources` key. PDLF `b11-reference.md` item 29 copies the template and changes only `role`. So m3 and routing are never wired. A second fault then applies: with no flags Python prints `pkg` and an empty line, `$(…)` strips the empty line, `tail -1` (line 148) returns the package name, and that name is passed to `anvil-app-server` as an extra argument. PR-09 cannot pass. `mb-3-cs-app1/tests/ts-config.yaml:59-64` already carries the block the template lacks.
- Right side: ts_local.sh and the real app file. Technical.
- Smallest correction: append to the template:
```yaml

# GitHub sources for the local runtime's dependency checkouts (ts_local.sh).
dependency_sources:
  "UGGJBAZUZ74XZ7VU": "https://github.com/sassycomapp/m3-custom-theme.git"
  "3PIDO5P3H4VPEMPL": "https://github.com/anvil-works/routing.git"
```
and in `ts_local.sh:148`: `| tail -1)"` → `| sed -n '2p')"`

### TS/tools/ts_local.sh — the local runtime has no encryption key and no platform credentials
- Kind: missing
- Severity: high
- Evidence: `ts_local.sh:95-96` writes only `uplink-key` and `client-uplink-key`; `init` (lines 74-75) makes no other key. `spec-client-instance-hosting.md:72` "`encryption-key`, `secret` | `encryption_key`, its copy `encryption_key_value` and the platform credentials"; `shared-f-002/specification.md:22` "on the App Server, every value comes from the settings file". Locally, `encrypt_with_key`, `get_platform_secret` and `keyed_hash` (used by f-009, f-018, f-020, f-044) all fail, so IN-13, the webhook tests, IN-12 and rate-limit tests cannot run on the local runtime, where `ts-method.md:64` puts them.
- Right side: f-002 and hosting. Technical.
- Smallest correction: `init` also writes a random 16-byte base64 `TS_ENCRYPTION_KEY` to `.env`; `start` adds to `anvil.conf.yaml` an `encryption-key` entry `encryption_key` and `secret` entries `encryption_key_value` (same value) and, with random local values, each platform credential named in f-002 specification 1.1. The App Server's exact syntax for these two options was not verified; take it from its documentation.

### TS/templates/conftest.py — test users get the wrong role value
- Kind: wrong
- Severity: high
- Evidence: `conftest.py:108` `user.update(enabled=True, confirmed_email=True, **{ROLE_COLUMN: role})`, called with `"Staff"` (`test_pr09_environment.py:40`) and with the matrix's `Owner`, `Manager` … (`access-matrix.yaml:10`). `authoritative-schema.md:28` "**Allowed values** are lowercase strings … Code compares against these exact strings"; `spec-testing-methodology-standards.md:100` `@require_role('owner', 'manager', 'admin')`. A correct app refuses every `TEST_` user, so IN-02 fails. `account_status` (f-001 1.2, `active`) is also left empty.
- Right side: schema and f-001. Technical.
- Smallest correction: `    user.update(enabled=True, confirmed_email=True, **{ROLE_COLUMN: role})` →
```python
    values = {"enabled": True, "confirmed_email": True, ROLE_COLUMN: role.lower()}
    if any(c["name"] == "account_status" for c in app_tables.users.list_columns()):
        values["account_status"] = "active"
    user.update(**values)
```

### TS/templates/conftest.py — a TEST_ Owner is refused every Owner-only function
- Kind: wrong
- Severity: high
- Evidence: `conftest.py:104-106` enrols an authenticator app (TOTP) for every role. `shared-f-001/scope.md:48` rule 11 "While any other kind of second factor is enrolled on an Owner's account, every Owner-only function is refused to that Owner"; specification 1.4 step 5 the same. So IN-02 (Owner rows), IN-13 (Vault), IN-14, SC-03 and SC-12 fail against a correct app.
- Right side: f-001. Technical.
- Smallest correction: add a module function
```python
def leave_only_fido2(email: str) -> None:
    connect("ANVIL_UPLINK_KEY")
    from anvil.tables import app_tables
    app_tables.users.get(email=email)["mfa"] = [{"type": "fido"}]
```
and after `anvil.users.login_with_email(...)` in `client_as` (line 142), in a separate process so the client session stays connected:
```python
        if role.lower() == "owner":
            with mp.get_context("spawn").Pool(1) as pool:
                pool.apply(leave_only_fido2, (user["email"],))
```
The entry's exact shape must match what the app's rule-11 check reads (not verified). Needs the `pythonpath` fix below.

### TS/tools/ts_scan.py, TS/templates/ts-config.yaml — ST-02 fails correct webhook, management and public functions
- Kind: wrong
- Severity: high
- Evidence: `ts_scan.py:682-689` demands a rate-limit marker on every callable and endpoint; marker list `[rate_limited]` (line 67; template line 12). `spec-security.md:37` "except an endpoint whose feature sets a limit of its own, and an endpoint that has already checked its caller's token or signature (f-009)". `shared-f-009/specification.md:15` "Every server function's role decorator calls it" (`check_rate`); no document has `rate_limited`. `shared-f-001/specification.md:107` names two decorators, `require_role` and `require_permission`; only the first is in `access_decorators`.
- Right side: spec-security, f-009, f-001. Technical.
- Smallest correction:
  - Template and `DEFAULT_CONFIG`: `access_decorators: [require_role]` → `access_decorators: [require_role, require_permission]`; `rate_limit_markers: [rate_limited]` → `rate_limit_markers: [require_role, require_permission, check_rate]`
  - `st30`, after `if k not in ("callable", "endpoint"): continue` add:
```python
            if k == "endpoint" and endpoint_path(fn) in set(self.cfg["webhook_paths"]) | set(self.cfg["management_paths"]):
                continue
```
(Signature checks stay proven by ST-09 and IN-07, tokens by IN-12.)

### TS/tools/ts_scan.py — ST-09 fails the ratified Stripe verification call
- Kind: wrong
- Severity: high
- Evidence: `ts_scan.py:655` accepts verification only when a call name holds "verify" or "signature". `adr-stripe-official-python-library-not-anvil-stripe-service.md:27` "The handler verifies the event with `stripe.Webhook.construct_event`". A correct Stripe handler is reported "does not verify a signature".
- Right side: ADR. Technical.
- Smallest correction: `if "verify" in name.lower() or "signature" in name.lower()]` → `if "verify" in name.lower() or "signature" in name.lower() or name.endswith("Webhook.construct_event")]`

### TS/tools/ts_scan.py — ST-06 fails a correct mb-5-mgmt
- Kind: wrong
- Severity: high
- Evidence: `ts_scan.py:833` fails every column named `client_id`. `adr-dependency-based-not-multi-tenant.md:17` "`mb-5-mgmt` keeps Mybizz's client registry, so its tables link to `clients`". Mgmt's audited schemas hold `client_id (link → clients)` in `client_billing`, `client_jobs`, `tickets` and more than a dozen other tables. Mgmt gets this suite (b11-config "Apps that get it | App 1 and App 5").
- Right side: ADR and Mgmt schemas. Technical.
- Smallest correction:
  - `if TENANT_RE.search(cname) or cname.lower() == "client_id":` → `if TENANT_RE.search(cname) or (cname.lower() == "client_id" and "clients" not in self.tables()):`
  - `ts-catalogue.md:58` after "(`tenant`, `client_id`, `org_id`, `instance_id`)" add "; `mb-5-mgmt`'s `client_id` links to its own `clients` registry are not one"

### TS ST-12 (catalogue, template, scanner) — allows remember-me, a remembered second factor and open sign-up
- Kind: contradiction
- Severity: high
- Evidence: `ts-catalogue.md:64` "remember-me and remembered second factor at most 7 days"; `ts-config.yaml:54-57` `7`, `7`, `allow_signup: null`; `ts_scan.py:779-786`. `shared-f-001/specification.md:19,21,23`: `allow_signup` `false`, `allow_remember_me` `false`, `mfa_timeout_days` `0`; scope rule 14 "Sign-in is never remembered between sessions". An app with 7-day remember-me and self sign-up passes.
- Right side: f-001 (audited, newer). Technical.
- Smallest correction:
  - Template lines 53-57: `# Users service and app settings (ST-12); RS-16 sets the two periods.` → `# Users service and app settings (ST-12), as f-001 specification 1.1 sets them.`; both `7` → `0`; `allow_signup: null      # true or false, as the access matrix decides` → `allow_signup: false`
  - `DEFAULT_CONFIG`: `"max_remember_me_days": 7, "max_mfa_timeout_days": 7` → `0`, `0`; `"allow_signup": None` → `False`
  - `ts_scan.py:779-781`: replace the `if users.get("allow_remember_me"):` block with `need(not users.get("allow_remember_me"), "remember-me is on")`
  - Catalogue: "remember-me and remembered second factor at most 7 days; embedding off" → "remember-me off, the second factor never remembered, self sign-up off; embedding off"

### TS IN-09 — the local mail catcher never receives the application's emails
- Kind: contradiction
- Severity: high
- Evidence: `ts-catalogue.md:104` "Each email has the right recipient, sender, content and unsubscribe link (local mail catcher)". `shared-f-018/specification.md` 1.3 step 3: `send_email` "sends it through the SES API"; only Anvil's Users service emails use SMTP (step 6). `ts_local.sh:159-161` redirects SMTP only. `ts-method.md:87` says tests replace each outside service locally, but rule 7 (line 48) lets tests reach the app only through Uplink and a browser, and no replacement mechanism exists.
- Right side: f-018 (audited). Technical.
- Smallest correction: `ts_local.sh start` runs a local stand-in for the SES API beside the mail catcher that delivers each accepted message into the catcher, and gives the runtime its address as a platform setting that f-018's outbound module reads; `ts-catalogue.md:104` "(local mail catcher)" → "(the local stand-in for SES, which delivers into the mail catcher)". This needs one matching line in f-018.

## MEDIUM

### TS/tools/ts_scan.py — ST-14 misses most theme text properties
- Kind: wrong
- Severity: medium
- Evidence: `ts_scan.py:203` `("text", "placeholder", "tooltip", "title", "label", "content")`. `component-inventory.yaml` also has `headline`, `supporting_text`, `overline`, `trailing_text` (ListItem), `subtitle`, `navigation_label` (TopAppBar), `supporting_text` (inputs), `items` (ButtonGroup). `spec-translation.md` section 5 lists `items`. English words in any of these pass "Every visible Designer text is a phrase key" (`ts-catalogue.md:65`).
- Right side: catalogue and spec-translation. Technical. (`spec-component-properties` rule 2 carries the same short list.)
- Smallest correction: add `"subtitle", "headline", "supporting_text", "overline", "trailing_text", "navigation_label", "items"` to `VISIBLE_TEXT_PROPS`; in `st_translation`, read an `items` value that starts `[` with `json.loads` and check each string.

### TS/tools/ts_scan.py — ST-02 never compares roles with the access matrix
- Kind: missing
- Severity: medium
- Evidence: `ts-catalogue.md:54` "its roles equal the access matrix"; `ts-conformance-checks.md:27` "naming exactly the allowed roles … ST-02, IN-02". `ts_scan.py:363-376` checks only that a decorator name is present; no code reads `access-matrix.yaml`. `@require_role('staff')` on an Owner-only function passes ST-02.
- Right side: catalogue. Technical.
- Smallest correction: add `access_matrix:` (path) to `ts-config.yaml`; in `st02` compare each `require_role(...)` argument list with that function's roles whose scope is not `none`, and report a difference.

### TS/tools/ts_scan.py — ST-04 misses the usual way of making a random code
- Kind: wrong
- Severity: medium
- Evidence: `ts_scan.py:754` requires the assigned value to be a direct `random.` call. `code = "".join(random.choice(d) for _ in range(6))` and `token = str(random.randint(…))` pass. `ts-catalogue.md:56` "no `random` for tokens".
- Smallest correction: `if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call) and dotted(node.value).startswith("random."):` → `if isinstance(node, ast.Assign) and any(isinstance(c, ast.Call) and dotted(c).startswith("random.") for c in ast.walk(node.value)):` and in the message `{dotted(node.value)}` → `random`

### TS/tools/ts_scan.py — ST-05 misses exception text in f-strings
- Kind: wrong
- Severity: medium
- Evidence: `ts_scan.py:487-489` flags only `str()`/`repr()`. `return {"message": f"Failed: {e}"}` passes "no exception text is returned to the client" (`ts-catalogue.md:57`).
- Smallest correction: after line 489 add:
```python
                        if isinstance(sub, ast.FormattedValue) and isinstance(sub.value, ast.Name) and sub.value.id in exc_names:
                            r.findings.append(Finding(rel(self.app, p), node.lineno, f"'{fn.name}' returns an exception's text"))
```

### TS/tools/ts_scan.py — ST-05 lets the Vault guard be swallowed
- Kind: wrong
- Severity: medium
- Evidence: `ts_scan.py:460` looks only at functions with "save" in the name; `:470-471` skips any `try` with no `AssertionError` handler. So `except Exception: return None` around the guard passes, as does anything in `update_business_profile` or `set_email_mode`. `shared-f-002/specification.md:68` "Every server function that saves a settings table … Its `AssertionError` is always raised again, never swallowed"; `ts-catalogue.md:57`.
- Smallest correction: remove the `if re.search(r"save", fn.name, re.I):` filter (call `self.guard_order(p, fn, r)` for every function) and replace lines 467-476 with:
```python
            if not isinstance(node, ast.Try) or not any(isinstance(n, ast.Assert) for s in node.body for n in ast.walk(s)):
                continue
            types = [dotted(h.type) if h.type is not None else "" for h in node.handlers]
            broad = [i for i, ty in enumerate(types) if ty in ("Exception", "BaseException", "")]
            if broad and ("AssertionError" not in types or min(broad) < types.index("AssertionError")):
                r.findings.append(Finding(rel(self.app, p), node.lineno,
                                          f"'{fn.name}': a broad handler can swallow the guard's AssertionError"))
```

### TS/templates/pytest.ini, conftest.py — race tests cannot run in separate processes
- Kind: wrong
- Severity: medium
- Evidence: `pytest.ini:5` `--import-mode=importlib` puts no test folder on `sys.path`; `conftest.py:157-162` `parallel` uses a `spawn` pool, whose child must import the target's module by name to unpickle it. A target defined in a test module cannot be imported, so IN-05, DM-01, DM-04 and DM-06 race tests fail or time out. (Read, not run.)
- Smallest correction: `testpaths = logic integration security` → `testpaths = logic integration security` + new line `pythonpath = .`

### TS/ts-catalogue.md IN-07 — refusal code and "old event" do not fit every gateway
- Kind: contradiction
- Severity: medium
- Evidence: `:102` "a forged, altered or old event gets 400". `spec-api-specification.md:66` "Reject invalid signatures with HTTP 400 (Easyship and SMSGate: 401, f-042, f-047)". No age rule exists for SNS: `shared-f-018` 1.2 step 2 checks signature and topic only; only Stripe's library has a tolerance. Correct handlers fail.
- Right side: spec-api and the features. Technical.
- Smallest correction: "a forged, altered or old event gets 400 and changes nothing" → "a forged or altered event gets 400 (Easyship and SMSGate: 401) and changes nothing, and so does a Stripe event older than the library's tolerance"

### TS/ts-catalogue.md SC-01, SC-02 — disagree with f-001
- Kind: contradiction
- Severity: medium
- Evidence: `:121` "ten failures lock the account"; `shared-f-001/scope.md:53` rule 13 "Five failed sign-ins for one email address within 15 minutes lock sign-in". An app that locks only at ten passes. Rule 9 also refuses passwords holding the application's, business's or email name, which SC-01 omits. `:122` "the Owner's high-value functions are refused"; rule 11 "every Owner-only function".
- Right side: f-001. Technical.
- Smallest correction: "breached passwords refused" → "breached passwords and passwords holding the application's name, the business's name or the email address refused"; "ten failures lock the account" → "five failures within 15 minutes lock sign-in for the address for 15 minutes"; "the Owner's high-value functions are refused" → "every Owner-only function is refused to an Owner"

### TS/ts-catalogue.md RL-16 — an Enterprise client fails it
- Kind: wrong
- Severity: medium
- Evidence: `:176` "every client database user carries its connection limit of 3"; `adr-fair-use-limits.md:28` "3; 10 for Enterprise".
- Smallest correction: "its connection limit of 3, 60-second" → "its connection limit of 3 (10 for an Enterprise client), 60-second"

### TS/ts-catalogue.md DC-12 — asks for dark tokens no design document defines
- Kind: contradiction
- Severity: medium
- Evidence: `:41` "all seven dark tokens are defined". `adr-dark-mode.md:14,18` the theme's palettes hold every dark token and an application adds no colour; PDLF `c20-config.md:74` "Colours … Never defined; chosen only from the theme's options". A correct `DESIGN.md` fails.
- Right side: f-010 ADR. Technical.
- Smallest correction: "all seven dark tokens are defined" → "light and dark colours come only from the chosen theme palette"

### TS/tools/ts_scan.py — ST-10 "packages pinned" is not checked
- Kind: missing
- Severity: medium
- Evidence: `ts-catalogue.md:62` lists "packages pinned" under tests run by the scanner; no ST-10 method reads any package list. An unpinned server package passes.
- Smallest correction: in `st18`, report each entry of the app's server package list in `anvil.yaml` that has no `==` version. (The list's key, expected under `runtime_options.server_spec`, was not verified.)

### TS/tools/ts_scan.py — ST-14 fails a correct mb-5-mgmt
- Kind: wrong
- Severity: medium
- Evidence: `ts_scan.py:1063-1068` requires every `en.py` key in every language file. `mb-5-mgmt-f-006-a` rule 2 "Mgmt is in English only"; Mgmt's emails and notices exist in five languages (f-072 specification section 6), so other-language files exist and every English-only screen key is reported missing.
- Right side: decision 22. Technical.
- Smallest correction: add `screens_english_only: false` to `ts-config.yaml` (true for Mgmt); when true, skip in the per-language loop the keys that come from form templates.

### TS/templates/ts-config.yaml — `RichText` is not approved
- Kind: contradiction
- Severity: medium
- Evidence: `:51` `approved_components` has no `RichText`; `spec-ui-standards.md:36` "**RichText** is used only for text whose formatting comes from the user or from content". The theme has no such component, so a correct blog or page form fails ST-11.
- Right side: spec-ui-standards. Technical. (`spec-nomenclature` 1.6 also lacks a `RichText` prefix.)
- Smallest correction: `Timer, Plot]` → `Timer, Plot, RichText]`

## LOW

### TS/ts-catalogue.md — stated counts are wrong
- Kind: wrong
- Severity: low
- Evidence: `:15` "`ST` | 13" but 15 are listed; `:16` "`LG` | 7" but LG-01 to LG-14 are listed; `:22` "**115**" but the true total is 124.
- Smallest correction: `| 13 |` → `| 15 |`; `| 7 |` → `| 14 |`; `**115**` → `**124**`

### TS/ts-catalogue.md SC-10 — allows card fields the Baseline forbids
- Kind: contradiction
- Severity: low
- Evidence: `:130` "on the gateway's page or fields"; `spec-regulatory-compliance-baseline.md:50` "card details are taken only on Stripe Checkout's hosted page, never in the app's own inputs".
- Smallest correction: "Payment is taken only on the gateway's page or fields" → "Payment is taken only in Stripe Checkout or the Stripe customer portal, never in the app's own inputs"

### TS/ts-conformance-checks.md — the second-factor reset rule is proved by a test that does not test it
- Kind: missing
- Severity: low
- Evidence: `:42` reset of a lost second factor or Vault code, "both logged | … | SC-04". SC-04 (`ts-catalogue.md:124`) covers sessions and credential changes only; neither reset.
- Smallest correction: in SC-04, "credential changes need the current password and send a notice" → "credential changes need the current password and send a notice; a second-factor reset and a Vault code reset work only by their emailed links, and each is logged"

### TS/tools/ts_scan.py — App 3 scan: App 2 is neither required nor approved
- Kind: wrong
- Severity: low
- Evidence: `:559-561` any dependency satisfies "no dependency on App 2" (the current `mb-3-cs-app3` with only m3 and routing passes). `:76` default `approved_dependencies` lacks App 2, and App 3 gets no `tests/ts-config.yaml` (b11-config), so an App 3 that does depend on App 2 fails ST-10. No document says how App 3's config is supplied.
- Smallest correction: add config key `app2_app_id`; in `st16` report when no dependency has that id, and in `st18` treat it as approved; `ts-method.md` section 9 states that App 3 is scanned with `--role app3 --config` naming App 1's `tests\ts-config.yaml`.

### TS/tools/ts_scan.py — ST-03 does not see encrypt or decrypt outside the Vault module
- Kind: missing
- Severity: low
- Evidence: `:385` matches only `secrets.get_secret`. `shared-f-002/scope.md:28` "Only the module `vault_service` encrypts, decrypts or reads a secret".
- Smallest correction: in `st05`, also report any call ending `secrets.encrypt_with_key` or `secrets.decrypt_with_key` outside `vault_module` (not counted in the one-call-site rule).

### TS/ts-catalogue.md ST-04 — claims an upload check the scanner does not have
- Kind: wrong
- Severity: low
- Evidence: `:56` "email headers and uploads checked"; `ts_scan.py` has no upload check. SC-07 (`:127`) attempts the upload attack.
- Smallest correction: "email headers and uploads checked" → "email headers checked (uploads are proven by SC-07)"

### TS/tools/ts_scan.py — `call_s` inside a loop passes
- Kind: wrong
- Severity: low
- Evidence: `:990` `.endswith("server.call")`; `ts-catalogue.md:63` "no server call inside a loop".
- Smallest correction: `.endswith("server.call")` → `.endswith(("server.call", "server.call_s"))`

### TS/tools/ts_scan.py — ST-14 is skipped when the translation module is missing
- Kind: wrong
- Severity: low
- Evidence: `:1025-1028` returns "skipped" even when form templates hold English words.
- Smallest correction: skip only when `not self.forms`; otherwise run the form-template loop and report a missing `client_code/shared/translations` as a finding.

### TS/tools/ts_scan.py — SES's "tenant" trips ST-06
- Kind: wrong
- Severity: low
- Evidence: `:103` matches the bare word `tenant`; `shared-f-018` 1.1 step 2 keeps the SES "tenant" in `config` key `ses`. Code reading `ses["tenant"]` fails; `ses_tenant` passes.
- Smallest correction: in `st15`, skip findings in f-018's email modules for the exact word `tenant`, or name the key `ses_tenant` in f-018.

### TS stale references
- Kind: broken-reference
- Severity: low
- Evidence: `ts-config.yaml:53` "RS-16 sets the two periods" (the register has no entry); `ts_report.py:5` "ts_contrast" (no such tool); `ts_scan.py:4` "ST-02 to ST-14" (ST-15 exists).
- Smallest correction: remove "RS-16 sets the two periods" (see the ST-12 finding); "ts_contrast, " → ""; "ST-14" → "ST-15".

## Files read in full

Audited (a finding that spans two files is counted once, under the first):

| File | Result |
|---|---|
| TS/ts-method.md | clean (mentioned in the IN-09 finding) |
| TS/ts-catalogue.md | 9 |
| TS/ts-conformance-checks.md | 1 |
| TS/ts-rule-soundness-register.md | clean |
| TS/templates/access-matrix.yaml | clean |
| TS/templates/conftest.py | 2 |
| TS/templates/pytest.ini | 1 |
| TS/templates/test_pr09_environment.py | clean |
| TS/templates/ts-config.yaml | 3 (dependency sources; RichText; stale references) |
| TS/tools/ts_local.sh | 1 (plus part of the dependency-sources finding) |
| TS/tools/ts_report.py | clean (mentioned in the stale-references finding) |
| TS/tools/ts_scan.py | 16 (plus parts of the ST-12 and stale-references findings) |

`tools/__pycache__/` (compiled file) was not read.
