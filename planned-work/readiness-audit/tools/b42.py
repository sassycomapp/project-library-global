"""Step 3, last group: local runtime (findings/x) - keys, platform credentials, dependency flags."""
import ed

T = ed.G + 'test-suite/'

ed.apply([
    (T + 'tools/ts_local.sh', 'TS_TEST_PASSWORD=%s\\nTS_ROLE_COLUMN=role\\n\' \\\n',
     'TS_TEST_PASSWORD=%s\\nTS_ROLE_COLUMN=role\\nTS_ENCRYPTION_KEY=%s\\nTS_MGMT_BEARER_TOKEN=%s\\nTS_EVENT_PUSH_TOKEN=%s\\n\' \\\n'),
    (T + 'tools/ts_local.sh', '"$(openssl rand -hex 24)" "$(openssl rand -hex 24)" "$(openssl rand -hex 16)" > "$APP_DIR/.env"',
     '"$(openssl rand -hex 24)" "$(openssl rand -hex 24)" "$(openssl rand -hex 16)" \\\n'
     '      "$(openssl rand -base64 16)" "$(openssl rand -hex 24)" "$(openssl rand -hex 24)" > "$APP_DIR/.env"'),
    (T + 'tools/ts_local.sh',
     '''      "$ANVIL_UPLINK_KEY" "$ANVIL_CLIENT_KEY" > "$RUN/anvil.conf.yaml"
''',
     '''      "$ANVIL_UPLINK_KEY" "$ANVIL_CLIENT_KEY" > "$RUN/anvil.conf.yaml"

    # The encryption key and the platform credentials of f-002 specification 1.1,
    # as the server's settings file holds them. Local values only, never real ones.
    : "${TS_ENCRYPTION_KEY:?.env has no TS_ENCRYPTION_KEY; remove .env and run init again}"
    {
      printf 'encryption-key:\\n  encryption_key: "%s"\\n' "$TS_ENCRYPTION_KEY"
      printf 'secret:\\n  encryption_key_value: "%s"\\n' "$TS_ENCRYPTION_KEY"
      printf '  mgmt_bearer_token: "%s"\\n  event_push_token: "%s"\\n' \\
        "$TS_MGMT_BEARER_TOKEN" "$TS_EVENT_PUSH_TOKEN"
      for name in aws_access_key_id aws_secret_access_key r2_access_key_id r2_secret_access_key \\
          oauth_state_key google_calendar_client_id google_calendar_client_secret meta_app_id meta_config_id; do
        printf '  %s: "%s"\\n' "$name" "$(openssl rand -hex 16)"
      done
      printf '  test_copy: "false"\\n  restore_drill: "false"\\n'
    } >> "$RUN/anvil.conf.yaml"
'''),
    (T + 'tools/ts_local.sh', '<<< "$(printf \'%s\\n\' "$PLAN" | tail -1)"', '<<< "$(printf \'%s\\n\' "$PLAN" | sed -n \'2p\')"'),
    (T + 'templates/ts-config.yaml', 'allow_signup: null      # true or false, as the access matrix decides\n',
     'allow_signup: null      # true or false, as the access matrix decides\n\n'
     '# GitHub sources for the local runtime\'s dependency checkouts (ts_local.sh\n'
     '# clones each dependency at the tag or branch declared in anvil.yaml).\n'
     'dependency_sources:\n'
     '  "UGGJBAZUZ74XZ7VU": "https://github.com/sassycomapp/m3-custom-theme.git"\n'
     '  "3PIDO5P3H4VPEMPL": "https://github.com/anvil-works/routing.git"\n'),
])
