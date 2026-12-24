"""Step 3, last group: scanner corrections (findings/x)."""
import ed

P = ed.G + 'test-suite/tools/ts_scan.py'

E = [
    ('checks of the test catalogue\'s ST tests (ST-02 to ST-14)', 'checks of the test catalogue\'s ST tests (ST-02 to ST-15)'),
    ('"access_decorators": ["require_role"],\n    "rate_limit_markers": ["rate_limited"],',
     '"access_decorators": ["require_role", "require_permission"],\n'
     '    "rate_limit_markers": ["require_role", "require_permission", "check_rate"],\n'
     '    "access_matrix": "",\n'
     '    "screens_english_only": False,\n'
     '    "app2_app_id": "",'),
    ('"max_remember_me_days": 7,\n    "max_mfa_timeout_days": 7,', '"max_mfa_timeout_days": 0,'),
    ('"allow_signup": None,\n}', '"allow_signup": False,\n}'),
    ('VISIBLE_TEXT_PROPS = ("text", "placeholder", "tooltip", "title", "label", "content")',
     'VISIBLE_TEXT_PROPS = ("text", "placeholder", "tooltip", "title", "label", "content", "subtitle", "headline",\n'
     '                      "supporting_text", "overline", "trailing_text", "navigation_label", "items")'),

    # ST-02: roles equal the access matrix; checked endpoints need no second limit.
    ('                    r.findings.append(Finding(rel(self.app, p), fn.lineno, f"HTTP endpoint \'{path or fn.name}\' is not a listed webhook, management or public endpoint"))\n        self.add(r)\n',
     '                    r.findings.append(Finding(rel(self.app, p), fn.lineno, f"HTTP endpoint \'{path or fn.name}\' is not a listed webhook, management or public endpoint"))\n'
     '        self.matrix_roles(r)\n'
     '        self.add(r)\n'
     '\n'
     '    def matrix_roles(self, r):\n'
     '        """The roles of each require_role decorator equal the access matrix."""\n'
     '        guarded = []\n'
     '        for p, fn, k in self.server_functions():\n'
     '            for d in fn.decorator_list:\n'
     '                if k == "callable" and isinstance(d, ast.Call) and dotted(d).split(".")[-1] == "require_role":\n'
     '                    roles = {a.value for a in d.args if isinstance(a, ast.Constant)}\n'
     '                    guarded.append((p, fn, roles))\n'
     '        if not guarded:\n'
     '            return\n'
     '        name = self.cfg.get("access_matrix") or ""\n'
     '        matrix = load_yaml(self.app / name) if name and (self.app / name).is_file() else None\n'
     '        if not matrix:\n'
     '            r.findings.append(Finding("tests/ts-config.yaml", 0, "access_matrix does not name a readable matrix; roles not compared"))\n'
     '            return\n'
     '        listed = matrix.get("server_functions") or {}\n'
     '        for p, fn, roles in guarded:\n'
     '            if fn.name not in listed:\n'
     '                r.findings.append(Finding(rel(self.app, p), fn.lineno, f"\'{fn.name}\' is not in the access matrix"))\n'
     '                continue\n'
     '            scope = listed[fn.name].get("scope") or {}\n'
     '            want = {role.lower() for role, s in scope.items() if s != "none" and role != "SignedOut"}\n'
     '            if roles != want:\n'
     '                r.findings.append(Finding(rel(self.app, p), fn.lineno,\n'
     '                                          f"\'{fn.name}\' allows {sorted(roles)}; the access matrix says {sorted(want)}"))\n'),
    ('            if k not in ("callable", "endpoint"):\n                continue\n            names = {n.split(".")[-1] for n in decorator_names(fn)}\n            called',
     '            if k not in ("callable", "endpoint"):\n                continue\n'
     '            # A webhook or management endpoint has checked its caller\'s signature or token (f-009).\n'
     '            if k == "endpoint" and endpoint_path(fn) in set(self.cfg["webhook_paths"]) | set(self.cfg["management_paths"]):\n'
     '                continue\n'
     '            names = {n.split(".")[-1] for n in decorator_names(fn)}\n            called'),

    # ST-03: only the Vault module encrypts or decrypts.
    ('        r.note = f"{len(calls)} call site(s)"\n',
     '        for p, t in self.trees.items():\n'
     '            if t is None or self.is_module(p, "vault_module"):\n'
     '                continue\n'
     '            for node in ast.walk(t):\n'
     '                if isinstance(node, ast.Call) and dotted(node).endswith(("secrets.encrypt_with_key", "secrets.decrypt_with_key")):\n'
     '                    r.findings.append(Finding(rel(self.app, p), node.lineno, f"{dotted(node)} called outside the vault-service module"))\n'
     '        r.note = f"{len(calls)} call site(s)"\n'),

    # ST-05: the Vault guard is never swallowed, in any function.
    ('                if re.search(r"save", fn.name, re.I):\n                    self.guard_order(p, fn, r)', '                self.guard_order(p, fn, r)'),
    ('        """In a save function, AssertionError must be re-raised before any broad handler."""',
     '        """AssertionError (the Vault guard) must be re-raised before any broad handler."""'),
    ('            if "AssertionError" not in types:\n                continue\n            idx = types.index("AssertionError")\n            broad = [i for i, ty in enumerate(types) if ty in ("Exception", "BaseException", "")]\n            if broad and min(broad) < idx:\n                r.findings.append(Finding(rel(self.app, p), node.lineno,\n                                          f"\'{fn.name}\': a broad handler comes before AssertionError"))\n',
     '            broad = [i for i, ty in enumerate(types) if ty in ("Exception", "BaseException", "")]\n'
     '            if not broad:\n                continue\n'
     '            if "AssertionError" in types:\n'
     '                if min(broad) < types.index("AssertionError"):\n'
     '                    r.findings.append(Finding(rel(self.app, p), node.lineno,\n'
     '                                              f"\'{fn.name}\': a broad handler comes before AssertionError"))\n'
     '            elif any(isinstance(n, ast.Assert) for s in node.body for n in ast.walk(s)) and any(\n'
     '                    not any(isinstance(s, ast.Raise) for s in node.handlers[i].body) for i in broad):\n'
     '                r.findings.append(Finding(rel(self.app, p), node.lineno,\n'
     '                                          f"\'{fn.name}\': a broad handler can swallow the guard\'s AssertionError"))\n'),
    ('                            r.findings.append(Finding(rel(self.app, p), node.lineno, f"\'{fn.name}\' returns an exception\'s text"))\n',
     '                            r.findings.append(Finding(rel(self.app, p), node.lineno, f"\'{fn.name}\' returns an exception\'s text"))\n'
     '                        if isinstance(sub, ast.FormattedValue) and isinstance(sub.value, ast.Name) and sub.value.id in exc_names:\n'
     '                            r.findings.append(Finding(rel(self.app, p), node.lineno, f"\'{fn.name}\' returns an exception\'s text"))\n'),

    # ST-10: App 3 depends on App 2; server packages are pinned.
    ('        if not deps:\n            r.findings.append(Finding("anvil.yaml", 0, "no dependency on App 2"))',
     '        app2 = self.cfg.get("app2_app_id")\n'
     '        if not deps or (app2 and app2 not in deps):\n'
     '            r.findings.append(Finding("anvil.yaml", 0, "no dependency on App 2"))'),
    ('        approved = set(self.cfg["approved_dependencies"])\n',
     '        approved = set(self.cfg["approved_dependencies"])\n'
     '        if self.cfg["role"] in ("app3", "client_instance") and self.cfg.get("app2_app_id"):\n'
     '            approved.add(self.cfg["app2_app_id"])\n'),
    ('                r.findings.append(Finding("anvil.yaml", 0, "Anvil Extras dependency"))\n        self.add(r)\n',
     '                r.findings.append(Finding("anvil.yaml", 0, "Anvil Extras dependency"))\n'
     '        requirements = self.app / "server_code" / "requirements.txt"\n'
     '        if requirements.exists():\n'
     '            for i, line in code_lines(requirements):\n'
     '                if line.strip() and "==" not in line:\n'
     '                    r.findings.append(Finding(rel(self.app, requirements), i, f"package not pinned: {line.strip()[:40]}"))\n'
     '        self.add(r)\n'),

    # ST-09: Stripe's own verification call counts.
    ('if "verify" in name.lower() or "signature" in name.lower()]',
     'if "verify" in name.lower() or "signature" in name.lower() or name.endswith("Webhook.construct_event")]'),

    # ST-04: a random value built through another call is still random.
    ('                if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call) and dotted(node.value).startswith("random."):',
     '                if isinstance(node, ast.Assign) and any(\n'
     '                        isinstance(c, ast.Call) and dotted(c).startswith("random.") for c in ast.walk(node.value)):'),
    ('f"{targets} made with {dotted(node.value)}"', 'f"{targets} made with random"'),

    # ST-12: the settings of f-001 specification 1.1.
    ('            if users.get("allow_remember_me"):\n                need((users.get("remember_me_days") or 0) <= self.cfg["max_remember_me_days"],\n                     f"remember_me_days is over {self.cfg[\'max_remember_me_days\']}")\n',
     '            need(not users.get("allow_remember_me"), "remember-me is on")\n'),
    ('"allow_signup differs from the access matrix")', '"allow_signup differs from the approved setting")'),

    # ST-06: Mgmt's own client registry is not tenant filtering.
    ('if TENANT_RE.search(cname) or cname.lower() == "client_id":',
     'if TENANT_RE.search(cname) or (cname.lower() == "client_id" and "clients" not in self.tables()):'),

    ('dotted(sub).endswith("server.call"):', 'dotted(sub).endswith(("server.call", "server.call_s")):'),

    # ST-14: a missing translation module does not hide words in forms; Mgmt's screens are English only.
    ('        if not tdir.exists():\n            r.skipped = "no client_code/shared/translations module"\n',
     '        if not tdir.exists() and not self.forms:\n            r.skipped = "no forms and no client_code/shared/translations module"\n'),
    ('        for f in sorted(tdir.glob("*.py")):',
     '        for f in sorted(tdir.glob("*.py")) if tdir.exists() else []:'),
    ('        if "en" not in langs:\n            r.findings.append(Finding(rel(self.app, tdir), 0, "en.py is missing"))\n            self.add(r)\n            return\n        en = langs["en"]\n',
     '        if "en" not in langs:\n            r.findings.append(Finding(rel(self.app, tdir), 0, "en.py is missing"))\n'
     '        en = langs.get("en", {})\n'),
    ('                    v = c.props.get(prop)\n                    if isinstance(v, str) and v.strip():\n                        if PHRASE_KEY_RE.fullmatch(v.strip()):\n                            used.setdefault(v.strip(), f"{rel(self.app, f)}:{c.line}")\n                        else:\n                            r.findings.append(Finding(rel(self.app, f), c.line,\n                                f"{c.name or \'component\'}.{prop} holds words, not a phrase key: {v.strip()[:40]!r}"))\n',
     '                    for v in visible_texts(prop, c.props.get(prop)):\n'
     '                        if PHRASE_KEY_RE.fullmatch(v):\n'
     '                            used.setdefault(v, f"{rel(self.app, f)}:{c.line}")\n'
     '                        else:\n'
     '                            r.findings.append(Finding(rel(self.app, f), c.line,\n'
     '                                f"{c.name or \'component\'}.{prop} holds words, not a phrase key: {v[:40]!r}"))\n'),
    ('            for key, text in en.items():\n                if key not in phrases:\n                    r.findings.append(Finding(f"{lang}.py", 0, f"missing key {key!r}"))\n',
     '            for key, text in en.items():\n                if key not in phrases:\n'
     '                    if not self.cfg.get("screens_english_only") or key in server_keys:\n'
     '                        r.findings.append(Finding(f"{lang}.py", 0, f"missing key {key!r}"))\n'),
    ('        for p in self.client + self.server:\n            text = p.read_text(encoding="utf-8", errors="replace")\n            for i, line in enumerate(text.splitlines(), 1):\n                for m in T_CALL_RE.finditer(line):\n',
     '        server_keys = set()\n'
     '        for p in self.client + self.server:\n            text = p.read_text(encoding="utf-8", errors="replace")\n            for i, line in enumerate(text.splitlines(), 1):\n                for m in T_CALL_RE.finditer(line):\n'
     '                    if p in self.server:\n'
     '                        server_keys.add(m.group(1))\n'),
    ('def placeholders(text) -> set:\n',
     'def visible_texts(prop: str, value) -> list[str]:\n'
     '    """The visible strings of one Designer property; items holds one label per entry or line."""\n'
     '    if not isinstance(value, str) or not value.strip():\n'
     '        return []\n'
     '    if prop != "items":\n'
     '        return [value.strip()]\n'
     '    if value.strip().startswith("["):\n'
     '        try:\n'
     '            entries = json.loads(value)\n'
     '        except ValueError:\n'
     '            return [value.strip()]\n'
     '        entries = [e[0] if isinstance(e, list) and e else e for e in entries]\n'
     '        return [e.strip() for e in entries if isinstance(e, str) and e.strip()]\n'
     '    return [line.strip() for line in value.splitlines() if line.strip()]\n'
     '\n\n'
     'def placeholders(text) -> set:\n'),
    ('import argparse\nimport ast\nimport os\n', 'import argparse\nimport ast\nimport json\nimport os\n'),

    # ST-15 was in the catalogue and not in the scanner.
    ('    # -- UI scans (forms are HTML templates',
     '    def st_ledger(self):\n'
     '        r = Result("ST-15", "Financial tables depend on nothing above them")\n'
     '        common = {"exchange_rates", "invoice", "invoice_items", "credit_notes", "credit_note_items",\n'
     '                  "payments", "webhook_log", "financial_audit_log"}\n'
     '        trade = {"bookings", "group_sessions", "sales_orders", "order_items", "work_orders", "packages",\n'
     '                 "customer_packages", "carts", "cart_items", "gift_cards"}\n'
     '        for name, t in self.tables().items():\n'
     '            for c in (t.get("columns", []) or []) if name in common else []:\n'
     '                if c.get("target") in trade:\n'
     '                    r.findings.append(Finding("anvil.yaml", 0, f"\'{name}.{c.get(\'name\')}\' links to \'{c.get(\'target\')}\'"))\n'
     '        self.add(r)\n'
     '\n'
     '    # -- UI scans (forms are HTML templates'),
    ('self.st39, self.st41, self.dd_scans, self.ui_scans,', 'self.st39, self.st41, self.dd_scans, self.st_ledger, self.ui_scans,'),
]

ed.apply([(P, o, n) for o, n in E])
ed.apply([(ed.G + 'test-suite/tools/ts_report.py', 'ts_contrast, ', '')])
