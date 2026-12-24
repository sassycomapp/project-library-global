# Records after step 3, Mgmt group
import shutil,re
R='/mnt/c/dev/project-library-global/planned-work/readiness-audit/'
S='/tmp/claude-1000/-home-dev-p-claude-workspace-Projects-Global/09dac518-461c-498a-aaaf-23c1af4f96af/scratchpad/'
for n in ('l-mgmt-features-a.md','m-mgmt-features-b-docs.md'): shutil.copyfile(S+n,R+'findings/'+n)

def sub(path,old,new,count=1):
    s=open(path,encoding='utf-8',newline='').read()
    assert s.count(old)==count,(path,old[:60],s.count(old))
    open(path,'w',encoding='utf-8',newline='').write(s.replace(old,new))

L=R+'remediation-log.md'
rows="""| 46 | Readers l and m, Mgmt: New client never wrote the `ses` setting and its write of `r2_bucket` was refused | Both keys "Mgmt only"; New client writes them (`tools/b24.py`, as rows 47 to 55) | f-004, Mgmt f-071 | `fcheck.py`: no new line; `mb-doc-check.py` clear on global |
| 47 | Restore of Mgmt's records could never succeed, and relied on a Vault copy that does not exist | Restores while Mgmt holds no client and no registration; keys entered again and client credentials replaced | Mgmt f-070 | As row 46 |
| 48 | Exit left move and limit rows for ever; the billing row had no stated fate | Move and limit rows deleted at removal; billing row kept 10 years with the registry record | Mgmt f-070, f-071; `spec-regulatory-compliance-baseline` | As row 46 |
| 49 | Missing column and sources: previous image digest, assisted setup, credential date, purge of Paddle events | Added | Mgmt f-070, f-071, f-072, f-076 | As row 46 |
| 50 | An Enterprise test copy could not be given the backup every move needs | The rule covers client instances; the test copy is skipped | Mgmt f-072 | As row 46 |
| 51 | Mgmt's Vault had no registered names, so would refuse its keys; an instance also holds the Meta ids | Names registered in a new `schema.md` (Claude's choice of names); rule and test corrected | Mgmt f-002-a | As row 46 |
| 52 | The incident notice to instances had no way to be sent | Server function `notify_owners` | Mgmt f-077, f-080 | As row 46 |
| 53 | Descriptions of Mgmt that disagreed with its features (open issue 10): activation state, a refusal, heartbeats, fair-use frequency, key reminders, referral columns, status endpoint, storage notice, what waits if Mgmt stops, a retired document | Corrected | f-003, f-012 decision, f-013, `spec-observability`, `mybizz-schema-impact`, Mgmt concept | As row 46 |
| 54 | The Paddle task created one product at 119 pounds only | One product per Mybizz product with every price it sells; section reference; bucket task names both folders | Mgmt `planned-work` | `mb-doc-check.py` clear on global |
| 55 | Mgmt tests used BR for business rules and DM for data; `ts-catalogue` gives BR to browser tests and DM to business domains | 86 rows retagged to LG and IN; wrong legend replaced in five files; one test added for f-080 rule 9; two rule numbers corrected | Mgmt test files | `fcheck.py`: 1,636 tests, no rule without a test |

"""
sub(L,"On 2026-12-24 `fcheck.py` and `parts.py` were rerun",rows+"On 2026-12-24 `fcheck.py` and `parts.py` were rerun")
s=open(L,encoding='utf-8',newline='').read().rstrip('\n')
s+="""
- A leaving client's billing row is kept 10 years with its registry record: a chargeback is still recorded in it after exit, and decision 34 gives one period for transaction records.
- A Mgmt database is "empty" for a restore when it holds no client and no registration.
- Mgmt's Vault names are those in `mb-5-mgmt-f-002-a/schema.md`.
"""
open(L,'w',encoding='utf-8',newline='').write(s)

T=R+'tools/ledger.py'
sub(T,"    return 'not checked','No finished reader; schema corrected (log row 6, 7); folder not audited'",
"    if base in rng(70,81): return 'corrected','findings/l and m applied'\n    return 'not checked','No finished reader; folder not audited'")
sub(T,"953 rules, 1,635 tests","953 rules, 1,636 tests")

A=R+'audit-state.md'
sub(A,"Phase 3: Mybizz-FDA documents, Mgmt schemas, Mybizz-Subs and Mybizz-CS features corrected.","Phase 3: Mybizz-FDA documents, Mgmt features and documents, Mybizz-Subs and Mybizz-CS features corrected.")
sub(A,"Not yet committed.\n- No reader is running.","Committed.\n- Step 3, third group (Mgmt features f-070 to f-081, adaptations and descriptions of Mgmt): done 2026-12-24 (`findings/l`, `findings/m`; `tools/b24.py`, `b25.py`). Not yet committed. The descriptions of `scoping-operation.md` open issue 10 are checked and corrected.\n- No reader is running.")
sub(A,"Step 3, next group: Mgmt features and descriptions. Then, one group per session: global decision records and policies; global specifications and Stripe documents;","Step 3, next group: global decision records and policies. Then, one group per session: global specifications and Stripe documents;")
sub(A,"5. Check `planned-work/paddle-account-and-product.md` (Mgmt), which names only the 119 pound product, and `mybizz-schema-impact.md`, which names a retired document.","5. Done 2026-12-24: the Mgmt documents (`findings/m`).")
sub(A,"- `parts.py`: 193 rows","- After the Mgmt group: `fcheck.py` 1,636 tests, no new line; `mb-doc-check.py` clear on global; on Mgmt the one new file, `mb-5-mgmt-f-002-a/schema.md`, gets its code at commit.\n- `parts.py`: 193 rows")
sub(A,"## Removal requests\n\n","## Removal requests\n\nR8, open: remove the sentence \"Each scope lists the columns it applies where it applies fewer than all.\" from section 2 of `mybizz-schema-impact.md`. The scope documents it speaks of are retired and every product applies its tables whole. Recommendation: yes.\n\n")
sub(A,"## Observations to judge (not yet findings or corrections)\n\n","## Observations to judge (not yet findings or corrections)\n\n- A few shared-feature tests sampled use BR or DM for matters that look like business rules (for example f-032). Mgmt's were corrected (log row 55). Check the group letters of the shared and product tests in step 7.\n")
print('records updated')
