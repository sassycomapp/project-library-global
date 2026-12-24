"""Step 3, last group: the App Server's built-in database unpacks into Java's temporary folder."""
import ed

T = ed.G + 'test-suite/tools/ts_local.sh'

ed.apply([(T, '    nohup "$VENV/bin/anvil-app-server" \\\n',
           '    # The built-in database unpacks into Java\'s temporary folder.\n'
           '    JAVA_TOOL_OPTIONS="-Djava.io.tmpdir=${TMPDIR:-/tmp}" nohup "$VENV/bin/anvil-app-server" \\\n')])
