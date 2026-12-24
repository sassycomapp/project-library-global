import re,sys
sys.path.insert(0,sys.argv[0].rsplit('/',1)[0])
from ed import *
M=PL('mb-5-mgmt')+'features/mb-5-mgmt-f-'
C="| `created_at` | datetime | When the row was created |"; U="| `updated_at` | datetime | When the row was last changed |"
W={}
for n,t,c in [('f-002','vault_codes','cu'),('f-003','registrations','u'),('f-003','onboarding_steps','cu'),('f-012','mgmt_outbox','u'),('f-019','campaign_clicks','c'),('f-026','clause_library','cu'),('f-027','page_views','cu'),('f-028','landing_page_metrics','cu'),('f-030','post_share_visits','cu')]:
    W.setdefault(SF+n+'/schema.md',[]).append((t,c))
for n,t,c in [('070','client_counters','cu'),('071','client_resources','cu'),('072','releases','u'),('072','release_instances','cu'),('072','image_findings','cu'),('073','client_health','cu'),('073','client_events','cu'),('073','health_alerts','cu'),('073','server_health','cu'),('074','servers','u'),('074','runner_jobs','u'),('074','client_moves','u'),('074','platform_keys','cu'),('075','client_limits','cu'),('076','client_billing','cu'),('076','paddle_events','cu'),('077','platform_messages','u'),('077','message_deliveries','cu'),('079','gateway_usage','cu'),('080','developer_messages','u'),('081','deadlines','c'),('081','company_dates','c')]:
    W.setdefault(M+n+'/schema.md',[]).append((t,c))
for p,L in W.items():
    s=open(p,encoding='utf-8',newline='').read()
    for t,c in L:
        m=re.search(r'^#{2,3} `'+t+r'`.*?\n(.*?)(?=^#{2,3} |\Z)',s,re.M|re.S); assert m,(p,t)
        b=m.group(1); ls=b.split('\n'); i=max(k for k,l in enumerate(ls) if l.startswith('|'))
        body='\n'.join(l for l in ls if l.startswith('|'))
        if ls[i].startswith('| `updated_at`') and 'c' in c: ins=i     # created before updated
        else: ins=i+1
        add=[]
        if 'c' in c: assert '`created_at`' not in body,(p,t); add.append(C)
        if 'u' in c: assert '`updated_at`' not in body,(p,t); add.append(U)
        ls[ins:ins]=add
        s=s[:m.start(1)]+'\n'.join(ls)+s[m.end(1):]
    s=re.sub(r'^updated: "[\d-]+"','updated: "2026-12-23"',s,count=1,flags=re.M)
    open(p,'w',encoding='utf-8',newline='').write(s); print('ok',p.replace(D,''),L)
