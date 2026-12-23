import re,glob,os,sys,json,collections
D='/mnt/c/dev/'; G=D+'project-library-global/'
dirs=sorted(glob.glob(G+'shared-features/shared-f-*'))+sorted(glob.glob(D+'dev-*/mb-*-project-library/features/mb-*-f-*'))
out=[];tables={};names={}
def rd(p): return open(p,encoding='utf-8').read() if os.path.exists(p) else None
ST={};keys={}
for d in dirs:
    n=os.path.basename(d); a=n.endswith('-a'); t={k:rd(f'{d}/{k}.md') for k in('readme','scope','specification','schema','tests')}
    ST[n]=t
    for k in t:
        if t[k] is None: out.append((n,'missing-file',k))
    s=t['scope'] or ''
    H=re.findall(r'^## (.+)$',s,re.M)
    for h in (['Rules'] if a else ['Purpose','Rules','Limits','Depends on']):
        if h not in H: out.append((n,'scope-section-missing',h))
    if not a and t['specification']:
        for i,h in enumerate(['Behaviour','Server functions','Data flow','Integrations','Security','Text and languages'],1):
            if f'## {i}. {h}' not in t['specification']: out.append((n,'spec-section-missing',h))
    m=re.search(r'^## Rules\n(.*?)(?=^## |\Z)',s,re.M|re.S)
    rules=[int(x) for x in re.findall(r'^(\d+)\. ',m.group(1),re.M)] if m else []
    if rules!=list(range(1,len(rules)+1)): out.append((n,'rule-numbering',rules))
    T=t['tests']
    if T:
        rows=[ [c.strip() for c in re.split(r'(?<!\\)\|',l)[1:-1]] for l in T.splitlines() if re.match(r'\| *f-\d',l)]
        ids=[r[0] for r in rows]
        dup=[i for i,c in collections.Counter(ids).items() if c>1]
        if dup: out.append((n,'dup-test-id',dup))
        num=re.search(r'f-(\d{3})',n).group(1)
        for r in rows:
            if len(r)!=6: out.append((n,'test-cols',r[0]))
            if not re.match(rf'f-{num}(-a)?-AT-\d+$',r[0]): out.append((n,'bad-test-id',r[0]))
            if r[-1] not in('LG','IN','SC','BR','DM'): out.append((n,'bad-group',r[0]+r[-1]))
        seq=[int(i.rsplit('-',1)[1]) for i in ids]
        if seq!=list(range(1,len(seq)+1)): out.append((n,'test-numbering',[x for i,x in enumerate(seq) if i and x!=seq[i-1]+1]))
        cov=set()
        for r in rows:
            for x in re.findall(r'\d+',r[4]): cov.add(int(x))
        un=[r for r in rules if r not in cov]
        if un: out.append((n,'rule-without-test',un))
        bad=sorted(x for x in cov if x not in rules)
        if bad: out.append((n,'test-names-unknown-rule',bad))
        ST[n]['nt']=len(rows)
    elif rules: out.append((n,'rule-without-test',rules))
    ST[n]['nr']=len(rules)
def addschema(owner,txt):
    cur=None; KEYS=[False]
    for l in txt.splitlines():
        if l.startswith('**Registered keys') or l.startswith('## Settings') or l.startswith('## Vault entries'): KEYS[0]=True
        elif re.match(r'^#{1,4} ',l): KEYS[0]=False
        m=re.match(r'^#{2,4} `(\w+)`(.*)',l)
        if m:
            cur=m.group(1)
            if cur in tables: out.append((owner,'table-defined-twice',cur+' also '+tables[cur]['o']))
            tables.setdefault(cur,{'o':owner,'c':{}}); continue
        if re.match(r'^#{1,4} ',l): cur=None if not m else cur
        c=re.match(r'^\| *((?:`\w+`(?:, *| and )?)+) *\| *([^|]+?) *\|',l)
        if c and KEYS[0]:
            for k in re.findall(r'`(\w+)`',c.group(1)):
                if k in keys: out.append((owner,'key-registered-twice',k+' also '+keys[k]))
                keys[k]=owner
        elif c and cur:
            for k in re.findall(r'`(\w+)`',c.group(1)):
                if k in tables[cur]['c']: out.append((owner,'col-twice',cur+'.'+k))
                tables[cur]['c'][k]=c.group(2)
for n,t in ST.items():
    if t['schema']: addschema(n,t['schema'])
addschema('authoritative',rd(G+'docs-platform/authoritative-schema.md'))
TY=re.compile(r'^(string|number|bool|date|datetime|media|simpleObject|links? → `?\w+`?)$')
for tn,t in tables.items():
    for c,ty in t['c'].items():
        if not TY.match(ty): out.append((t['o'],'odd-type',f'{tn}.{c}: {ty}'))
        m=re.match(r'links? → `?(\w+)',ty)
        if m and m.group(1) not in tables: out.append((t['o'],'link-to-unknown-table',f'{tn}.{c} → {m.group(1)}'))
    if t['c'] and 'created_at' not in t['c']: out.append((t['o'],'no-created_at',tn))
    if not t['c']: out.append((t['o'],'no-columns',tn))
# table.column refs
allc=collections.defaultdict(set)
for n,t in ST.items():
    for k in('scope','specification','tests','readme','schema'):
        for a,b in re.findall(r'`(\w+)\.(\w+)[^`]*`',t[k] or ''):
            if a in tables and b not in tables[a]['c'] and b not in('md','py','csv') and not b.endswith('_') and not (a=='config' and b in keys): out.append((n,'unknown-column',f'{k}: {a}.{b}'))
    df=re.search(r'^## 3\. Data flow\n(.*?)(?=^## )',t['specification'] or '',re.M|re.S)
    if df:
        for l in df.group(1).splitlines():
            if l.startswith('|'):
                c=l.split('|')[1]
                for x in re.findall(r'`(\w+)`',c):
                    if x not in tables and '_' in x or (x not in tables and re.fullmatch('[a-z]+',x)): out.append((n,'dataflow-name-not-table',x+'  <<'+c.strip()[:90]))
for n,t in ST.items():
    seen=set()
    for k in('scope','specification','tests','schema'):
        for x in re.findall(r'`config` (?:key |keys )?`(\w+)`|`(\w+_last_run)`',t[k] or ''):
            x=x[0] or x[1]
            if x not in keys and x not in seen: seen.add(x); out.append((n,'config-key-unregistered',k+': '+x))
json.dump({'tables':tables,'st':{n:{'nr':t['nr'],'nt':t.get('nt',0)} for n,t in ST.items()}},open(os.environ.get('OUT','/dev/null'),'w'))
want=sys.argv[1:] 
c=collections.Counter(o[1] for o in out); print(dict(c)); print('tables',len(tables),'rules',sum(t['nr'] for t in ST.values()),'tests',sum(t.get('nt',0) for t in ST.values()))
for o in out: print(*o,sep=' | ')
