# Step 3, Mgmt group: findings l (f-070 to f-074, adaptations) and m (f-075 to f-081, descriptions)
import glob,re
from ed import *
P=PL('mb-5-mgmt'); F=P+'features/mb-5-mgmt-'; DS=G+'docs-standard-global/'
def f(n,k): return F+n+'/'+k+'.md'
ADR=SF+'f-012/decisions/adr-mybizz-management-visibility.md'
OBS=G+'specifications-global/spec-observability.md'
apply([
# New client: ses never written, r2_bucket refused
(SF+'f-004/schema.md',"the keys are platform credentials (f-002) | f-008","the keys are platform credentials (f-002); Mgmt only | f-008"),
(SF+'f-004/schema.md',"the keys are platform credentials (f-002) | f-018","the keys are platform credentials (f-002); Mgmt only | f-018"),
(f('f-071','specification'),"Writes `mgmt_endpoint` and `r2_bucket` (f-004) and creates","Writes `mgmt_endpoint`, `r2_bucket` and `ses` (f-004) with `set_platform_config` and creates"),
(f('f-071','specification'),"`onboarded_at` and `state` `active` through `amend_client` |","`onboarded_at` and `state` `active` through `amend_client`; sets `client_resources.credentials_replaced_at` |"),
# Exit: working rows never deleted, billing row had no fate
(f('f-071','specification'),"`release_instances` (f-072), `client_resources`,","`release_instances` (f-072), `client_moves` (f-074), `client_limits` (f-075), `client_resources`,"),
(f('f-070','specification'),"its remaining `client_jobs` rows (f-071) and its `referrals` rows (f-076)","its remaining `client_jobs` rows (f-071) and its `referrals` and `client_billing` rows (f-076)"),
(f('f-070','scope'),"its registry record, amendment log and referrals are kept 10 years","its registry record, amendment log, referrals and billing record (`client_billing`, f-076) are kept 10 years"),
(f('f-070','tests'),"The client, its amendments and referrals deleted;","The client, its amendments, referrals and billing row deleted;"),
(G+'specifications-global/spec-regulatory-compliance-baseline.md',"Client registry, amendment log and referrals in Mgmt, after exit","Client registry, amendment log, referrals and billing record in Mgmt, after exit"),
# Restore of Mgmt's records could never succeed; the Vault copy it relied on does not exist
(f('f-070','specification'),"reads that day's file into Mgmt only when every Mgmt table it holds is empty, else refuses `not_empty`; the Vault is restored from its own copy (`mb-5-mgmt-f-002-a`).",
 "reads that day's file into Mgmt only while Mgmt holds no `clients` and no `registrations` row, else refuses `not_empty`; the rows made since set-up are replaced by the file's. The Vault is not in the copy: the Owner enters Mybizz's keys again, and `restore_records` starts the replacement job of `mb-5-mgmt-f-071` 1.7 for every client with a `client_resources` row; a job that fails because a key is not yet entered is continued with `retry_job`."),
(f('f-070','schema'),"empty unless `suspended`","empty unless `suspended`, `exiting` or `exited`"),
(f('f-070','schema'),"| `assisted_setup` | bool | f-070 |","| `assisted_setup` | bool | f-076 |"),
(f('f-076','specification'),"then `plan`, `price_currency`, the `client_billing` row","then `plan`, `price_currency`, `assisted_setup`, the `client_billing` row"),
(f('f-076','specification'),"`reconcile_billing`, `write_summaries` (daily).","`reconcile_billing`, `write_summaries` (daily) and `purge_paddle_events`, which daily deletes `paddle_events` rows over 12 months old."),
# Releases
(f('f-071','schema'),"| `image_digest` | string | The release image the container runs; written at New client and by f-072 |",
 "| `image_digest` | string | The release image the container runs; written at New client and by f-072 |\n| `previous_digest` | string | The image before the last move; written by f-072 |"),
(f('f-072','scope'),"No instance is moved without a fresh copy","No client instance is moved without a fresh copy"),
(f('f-072','specification'),"2. Call `pre_release_backup` (f-008).","2. Call `pre_release_backup` (f-008), except for an Enterprise test copy, which holds no key to a bucket (f-011)."),
(f('f-072','specification'),"4. Store the previous and new digest in `client_resources` (f-071).","4. Store the previous and new digest in `client_resources` (f-071); for an Enterprise test copy, store the previous digest in its `release_instances` row only."),
# Mgmt's Vault: an instance also holds the Meta ids
(f('f-002-a','scope'),"A client instance holds none of them except the Google calendar client, as a platform credential","A client instance holds none of them except the Google calendar client and the Meta app id and configuration id, as platform credentials"),
(f('f-002-a','tests'),"the instance holds only the Google calendar client","the instance holds only the Google calendar client and the Meta app id and configuration id"),
(f('f-002-a','readme'),"This adaptation owns no table.","This adaptation owns no table; `schema.md` registers its Vault names."),
# Incident notice had no sender
(f('f-077','specification'),"sends a message with that one user as audience, by the same deliveries.",
 "sends a message with that one user as audience, by the same deliveries. `notify_owners(clients, texts)`, server-only, does the same with the Owners of those clients as audience and no email (f-080 incidents)."),
(f('f-077','specification'),"Server-only: `notify_user` (f-078), ","Server-only: `notify_user` (f-078), `notify_owners` (f-080), "),
(f('f-077','specification'),"Compose, `notify_user` |","Compose, `notify_user`, `notify_owners` |"),
(f('f-077','tests'),"List every caller of `send_message` and `notify_user`","List every caller of `send_message`, `notify_user` and `notify_owners`"),
(f('f-077','tests'),"`notify_user` only by f-078;","`notify_user` only by f-078 and `notify_owners` only by f-080;"),
(f('f-080','specification'),"also gets an f-077 message without a second email","also gets an f-077 message through `notify_owners`, without a second email"),
# Shared documents describing Mgmt
(SF+'f-013/specification.md',"in the client registry and sets it active; provisioning starts","in the client registry in state `provisioning` (`mb-5-mgmt` f-070) and starts provisioning (f-071)"),
(SF+'f-003/specification.md',"`confirmation_needed`, `mgmt_unavailable` |","`confirmation_needed`, `mgmt_unavailable`, `zone_unavailable` |"),
(ADR,"It stores each heartbeat in its client registry table,","It keeps only the latest heartbeat's figures, in the client's registry record and health record (`mb-5-mgmt` f-073),"),
(ADR,"Continuous, and daily for sizes and monthly totals","Every 15 minutes; email counts arrive once a day"),
(ADR,"before each Hetzner or Ubicloud key is due for replacement","before each Hetzner, Ubicloud, Paddle or Groq API key, or the Polly keys, is due for replacement"),
(ADR,"`referrer_id` and `referred_id` (each a `client_id`), `state` (`pending`, `confirmed`, `used` or `void`), `registered_at`, `confirmed_at` and `used_at`",
 "`referrer_id` and `client_id` (the referring and the referred client), `state` (`pending`, `confirmed`, `used` or `void`), `first_transaction_id`, `used_transaction_id`, `created_at` and `updated_at`"),
(OBS,"reports a fault when the application fails when any heartbeat check fails","reports a fault when the application itself fails, when any heartbeat check fails"),
(OBS,"| Notice at 8 GB | Client |","| Notice at 8 GB | Client and developer |"),
(G+'docs-platform/project-suite-scope/mybizz-schema-impact.md',"PDLF builds its schema from `mb-1-fda-schema-scope.md`.","PDLF builds its schema from the `schema.md` of each feature the register gives `mb-1-fda`."),
# Mgmt documents
(P+'docs-local/mb-5-mgmt-concept.md',"Only AI and voice on Mybizz's keys pause, and each instance falls back as f-022 and suite design section 5.2 set out.",
 "Only what passes through Mgmt waits: AI and voice on Mybizz's keys (each instance falls back as f-022 and suite design section 5.2 set out), incoming WhatsApp messages (Meta sends them again), new WhatsApp and Google Calendar connections, Help messages (kept in the instance and sent later), plan changes, the Paddle portal link and domain record requests."),
(P+'planned-work/paddle-account-and-product.md',"create the subscription product (£119 a month before tax, the annual price at 10 times the monthly price, assisted setup as a one-off price of one month's price)",
 "create one Paddle product for each Mybizz product, with one price for each plan it sells, each before tax, in pounds with the other market currencies as price overrides (Client Billing section 1.1): Mybizz-CS, Mybizz-Subs and Mybizz-Ecom £119 a month or £1,190 a year, and Enterprise £299 a month or £2,990 a year; Mybizz-FDA £45 a month, with no annual price; for each product, assisted setup as a one-off price of one month's price"),
(P+'planned-work/paddle-account-and-product.md',"recorded in Client Billing section 2;","recorded in Client Billing section 1.1;"),
(P+'planned-work/mgmt-r2-bucket.md',"which holds Paddle's billing notifications.","which holds Paddle's billing notifications (`paddle/`) and the daily copy of Mgmt's records (`records/`)."),
# Tests
(f('f-079','tests'),"| Open Gateway | Refused | 7 | SC |","| Open Gateway | Refused | — | SC |"),
(f('f-080','tests'),"| `steps_missing` | 9 | BR |","| `steps_missing` | 5 | BR |"),
])
s=open(f('f-080','tests'),encoding='utf-8').read()
last=[l for l in s.split('\n') if l.startswith('| f-080-AT-12 |')]
assert len(last)==1 and 'f-080-AT-13' not in s
apply([(f('f-080','tests'),last[0],last[0]+"\n| f-080-AT-13 | An incident just closed; another closed 6 years and a day ago | Run `check_incidents` | The new one's review is due 14 days after closing; the old one is deleted | 9 | LG |")])
# Test group letters: Mgmt used BR for business rules and DM for data; ts-catalogue has BR browser, DM business domains
LEG="Groups: LG languages, IN integration, SC security, BR business rules, DM data."
CAT="Groups are those of [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md)."
n=0
for p in sorted(glob.glob(P+'features/*/tests.md')):
    s=open(p,encoding='utf-8',newline='').read()
    t,a=re.subn(r'^(\| *f-\d.*\| )BR( \|)$',r'\1LG\2',s,flags=re.M)
    t,b=re.subn(r'^(\| *f-\d.*\| )DM( \|)$',r'\1IN\2',t,flags=re.M)
    t=t.replace(LEG,CAT)
    if t!=s:
        t=re.sub(r'^updated: "[\d-]+"','updated: "2026-12-24"',t,count=1,flags=re.M)
        open(p,'w',encoding='utf-8',newline='').write(t); n+=a+b
print('rows retagged',n)
# New file: Mgmt's registered Vault names
V=f('f-002-a','schema')
rows=[('`client_{reference}_mgmt_bearer_token`',"A client's management bearer token",'instance','f-071'),
('`client_{reference}_oauth_state_key`',"A client's OAuth state key",'instance','f-074'),
('`runner_job_key`','The key that encrypts secret job arguments','instance','f-074'),
('`database_admin_address`, `database_provisioning_password`','The database service address and provisioning role password','owner','f-074'),
('`ubicloud_api_key`','Ubicloud API key','owner','f-074'),
('`hetzner_api_key_{product}`',"One product's Hetzner API key",'owner','f-074'),
('`cloudflare_api_token`','Cloudflare API token','owner','f-071'),
('`mybizz_r2_access_key_id`, `mybizz_r2_secret_access_key`',"Keys to Mybizz's own R2 bucket",'owner','f-070, f-076'),
('`aws_ses_access_key_id`, `aws_ses_secret_access_key`, `ses_smtp_password`','Amazon SES keys','owner','f-071'),
('`aws_polly_access_key_id`, `aws_polly_secret_access_key`','Amazon Polly keys','owner','f-079'),
('`groq_api_key`','Groq API key','owner','f-079'),
('`paddle_api_key`, `paddle_notification_secret`','Paddle API key and notification secret','owner','f-076'),
('`google_client_id`, `google_client_secret`','Google calendar client','owner','f-074'),
('`meta_app_id`, `meta_config_id`, `meta_app_secret`, `meta_webhook_verify_token`','Meta app','owner','f-074'),
('`freeagent_client_id`, `freeagent_client_secret`','FreeAgent app','owner','f-081'),
('`freeagent_access_token`, `freeagent_refresh_token`','FreeAgent tokens','instance','f-081'),
('`uptimerobot_api_key`','UptimeRobot API key','owner','f-073')]
body=['---','title: "mb-5-mgmt-f-002-a-schema"','updated: "2026-12-24"','---','# mb-5-mgmt-f-002-a — Schema','',
'This adaptation owns no table. It registers the names Mgmt\'s Vault accepts, in the `vault` table of `shared-f-002` (rule 3 there).','',
'## Vault entries','','| Name | Holds | Entered by | Mgmt feature |','|---|---|---|---|']+['| '+' | '.join(r)+' |' for r in rows]
open(V,'x',encoding='utf-8',newline='').write('\n'.join(body)+'\n')
print('written',V)
