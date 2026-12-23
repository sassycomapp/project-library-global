"""edit helper: ed.apply([(path, old, new), ...]); each old must occur exactly once; keeps LF; bumps updated date"""
import re,os
D='/mnt/c/dev/'; G=D+'project-library-global/'; SF=G+'shared-features/shared-'
def PL(s): return f'{D}dev-{s}/{s}-project-library/'
def apply(edits):
    ok=0; bad=[]
    for p,o,n in edits:
        s=open(p,encoding='utf-8',newline='').read()
        c=s.count(o)
        if c!=1: bad.append((p.replace(D,''),c,o[:80])); continue
        s=s.replace(o,n)
        s=re.sub(r'^updated: "[\d-]+"','updated: "2026-12-23"',s,count=1,flags=re.M)
        open(p,'w',encoding='utf-8',newline='').write(s); ok+=1
    print('applied',ok,'of',len(edits)); [print('NOT APPLIED',b) for b in bad]
