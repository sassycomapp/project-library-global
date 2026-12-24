"""Step 7: the readme links of f-044 and f-045 that findings/f left open."""
import ed

HOSTING = ('- Where the instance runs, in [[[default:specifications-global/spec-client-instance-hosting]]]'
           '(C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md).')
FAIR = ('- The fair-use limits, in [[[default:adr-global/adr-fair-use-limits]]]'
        '(C:/dev/project-library-global/adr-global/adr-fair-use-limits.md).')

for folder, links in (('f-044', [HOSTING]), ('f-045', [HOSTING, FAIR])):
    p = ed.SF + folder + '/readme.md'
    lines = open(p, encoding='utf-8').read().split('\n')
    last = max(i for i, line in enumerate(lines) if line.startswith('- '))
    ed.apply([(p, lines[last], lines[last] + '\n' + '\n'.join(links))])
