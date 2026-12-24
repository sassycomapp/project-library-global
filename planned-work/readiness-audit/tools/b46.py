"""Step 3, last group: test templates, the SES stand-in and the configuration template (findings/x)."""
import ed

T = ed.G + 'test-suite/'
L = T + 'tools/ts_local.sh'
C = T + 'templates/conftest.py'
Y = T + 'templates/ts-config.yaml'

ed.apply([
    # IN-09: the application sends through the SES API, which never reached the mail catcher.
    (L, 'MAIL_PORT=8025\n', 'MAIL_PORT=8025\nSES_PORT=8026\n'),
    (L, 'for name in app-server mail; do', 'for name in app-server mail ses; do'),
    (L, 'for port in "$PORT" "$MAIL_PORT" 2525; do\n    fuser -k', 'for port in "$PORT" "$MAIL_PORT" "$SES_PORT" 2525; do\n    fuser -k'),
    (L, 'for port in "$PORT" "$MAIL_PORT" 2525; do\n      if fuser', 'for port in "$PORT" "$MAIL_PORT" "$SES_PORT" 2525; do\n      if fuser'),
    (L, '    echo $! > "$RUN/mail.pid"\n',
     '    echo $! > "$RUN/mail.pid"\n\n'
     '    # The application sends through the SES API: the AWS SDK of the runtime is\n'
     '    # pointed at a local stand-in, which delivers into the mail catcher.\n'
     '    nohup "$VENV/bin/python" "$(dirname "$(realpath "${BASH_SOURCE[0]}")")/ses_standin.py" \\\n'
     '      "$SES_PORT" "$RUN/mail" > "$RUN/ses.log" 2>&1 &\n'
     '    echo $! > "$RUN/ses.pid"\n'
     '    export AWS_ENDPOINT_URL_SESV2="http://127.0.0.1:$SES_PORT"\n'),

    # A correct application refuses capitalised roles and an Owner with a non-FIDO2 factor.
    (C, '    user.update(enabled=True, confirmed_email=True, **{ROLE_COLUMN: role})\n',
     '    values = {"enabled": True, "confirmed_email": True, ROLE_COLUMN: role.lower()}\n'
     '    if any(column["name"] == "account_status" for column in app_tables.users.list_columns()):\n'
     '        values["account_status"] = "active"\n'
     '    user.update(**values)\n'),
    (C, 'def remove_test_users():\n',
     'def leave_only_fido2(email: str) -> None:\n'
     '    """f-001 rule 11: an Owner with any other kind of second factor enrolled is\n'
     '    refused every Owner-only function. Runs in its own process, so the signed-in\n'
     '    client connection stays open."""\n'
     '    code = ("import os, sys, anvil.server\\n"\n'
     '            "from anvil.tables import app_tables\\n"\n'
     '            "anvil.server.connect(os.environ[\'ANVIL_UPLINK_KEY\'], url=sys.argv[2], quiet=True)\\n"\n'
     '            "app_tables.users.get(email=sys.argv[1])[\'mfa\'] = [{\'type\': \'fido\'}]\\n")\n'
     '    subprocess.run([sys.executable, "-c", code, email, UPLINK_URL], check=True, timeout=60)\n'
     '\n\n'
     'def remove_test_users():\n'),
    (C, '        anvil.users.login_with_email(user["email"], user["password"], mfa=mfa)\n',
     '        anvil.users.login_with_email(user["email"], user["password"], mfa=mfa)\n'
     '        if role.lower() == "owner":\n'
     '            leave_only_fido2(user["email"])\n'),
    (C, 'import os\nimport sys\n', 'import os\nimport subprocess\nimport sys\n'),
    (T + 'templates/pytest.ini', 'testpaths = logic integration security\n', 'testpaths = logic integration security\npythonpath = .\n'),

    (Y, 'access_decorators: [require_role]\n', 'access_decorators: [require_role, require_permission]\n'),
    (Y, 'rate_limit_markers: [rate_limited]\n', 'rate_limit_markers: [require_role, require_permission, check_rate]\n'),
    (Y, 'public_functions: []\n', 'public_functions: []\n\n'
     '# The access matrix the decorators\' roles are compared with (ST-02), as a path\n'
     '# from the app folder.\n'
     'access_matrix: ""\n'),
    (Y, '# for App 3 and client instances, App 2 as well.\n',
     '# for App 3 and client instances, App 2 as well (app2_app_id).\n'),
    (Y, 'approved_dependencies: ["UGGJBAZUZ74XZ7VU", "3PIDO5P3H4VPEMPL"]\n',
     'approved_dependencies: ["UGGJBAZUZ74XZ7VU", "3PIDO5P3H4VPEMPL"]\n'
     'app2_app_id: ""\n'),
    (Y, 'Image, Spacer, Timer, Plot]', 'Image, Spacer, Timer, Plot, RichText]'),
    (Y, '# Users service and app settings (ST-12); RS-16 sets the two periods.\nmax_remember_me_days: 7\nmax_mfa_timeout_days: 7\n',
     '# Users service and app settings (ST-12), as f-001 specification 1.1 sets them.\nmax_mfa_timeout_days: 0\n'),
    (Y, 'allow_signup: null      # true or false, as the access matrix decides\n',
     'allow_signup: false\n\n'
     '# True for mb-5-mgmt only: its screens are in English; its emails are not (ST-14).\n'
     'screens_english_only: false\n'),
])
