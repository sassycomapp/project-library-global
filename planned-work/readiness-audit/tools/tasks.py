import re,glob
for p in sorted(glob.glob('/mnt/c/dev/project-library-global/shared-features/*/specification.md'))+sorted(glob.glob('/mnt/c/dev/dev-*/mb-*-library/features/*/specification.md')):
    t=open(p,encoding='utf-8').read(); f=p.split('/')[-2].replace('shared-','').replace('mb-','')
    for s in re.split(r'(?<=[.;|:])\s|\n',t):
        if re.search(r'\b(every (hour|day|\d+ minutes)|hourly|daily|nightly|weekly|monthly)\b',s) and re.search(r'\b(runs?|tasks?|scheduled)\b',s) and re.search(r'`[a-z]+_[a-z_]+`',s):
            print(f,'|',s.strip()[:230])
