import re,glob,os
D='/mnt/c/dev/';G=D+'project-library-global/'
rows=[]
for l in open(G+'docs-platform/project-suite-scope/mybizz-feature-register.md',encoding='utf-8'):
    m=re.match(r'\| *(f-\d{3}(?:\.\d+)?)( ◆)? *\|',l)
    if m:
        c=[x.strip() for x in l.strip().strip('|').split('|')]; rows.append((m.group(1),c[1],c[2].strip('`'),c[3:],bool(m.group(2))))
if __name__=='__main__':
    print(len(rows),'rows',sum('.' not in r[0] for r in rows),'main',sum('.' in r[0] for r in rows),'parts','diamonds',sum(r[4] for r in rows))
    sh=[r for r in rows if r[2].startswith('shared') and '.' not in r[0]]; print('shared',len(sh),'project',len([r for r in rows if not r[2].startswith('shared')]))
    for no,name,fo,use,_ in rows:
        base=no.split('.')[0]
        p=G+'shared-features/'+fo if fo.startswith('shared') else glob.glob(D+f'dev-*/*-project-library/features/{fo}')[0]
        s=open(p+'/scope.md',encoding='utf-8').read()
        if '.' in no:
            n=no.split('.')[1]
            hit=re.search(rf'^(?:#+ |\| *|- ).*?(?:{re.escape(no)}|\.{n})(?!\d)\s*\|?[ :—-]*(.*)$',s,re.M)
            if not hit: print('PART NOT IN SCOPE',no,name)
            elif name[:14].lower() not in hit.group(0).lower(): print('name differs',no,'|',name[:70],'|',hit.group(0)[:110])
    # parts named in scope but not in the register
    for r in rows:
        if '.' in r[0]: continue
        fo=r[2]; p=G+'shared-features/'+fo if fo.startswith('shared') else glob.glob(D+f'dev-*/*-project-library/features/{fo}')[0]
        parts={x[0] for x in rows if x[0].startswith(r[0]+'.')}
        s=open(p+'/scope.md',encoding='utf-8').read()
        ex=set(re.findall(r'^- (\.\d+) ',s,re.M))|set('.'+x for x in re.findall(rf'{r[0]}\.(\d+)',s))
        miss={x for x in ex if r[0]+x not in parts}
        if miss: print('scope parts not in register',r[0],sorted(miss))
        use=[u for u in r[3]]
        for s_,u in zip(['mb-1-fda','mb-2-subs','mb-3-cs','mb-4-ecom','mb-5-mgmt'],zip(*[x[3] for x in rows if x[0].startswith(r[0])]) ):
            a=os.path.isdir(f'{D}dev-{s_}/{s_}-project-library/features/{s_}-{r[0]}-a')
            if ('A' in u)!=a: print('adaptation mismatch',r[0],s_,u,a)
