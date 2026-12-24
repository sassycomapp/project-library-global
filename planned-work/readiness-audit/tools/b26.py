# Removal R8, approved by David on 2026-12-24
import re
G='/mnt/c/dev/project-library-global/'; R=G+'planned-work/readiness-audit/'
def sub(path,old,new):
    s=open(path,encoding='utf-8',newline='').read()
    assert s.count(old)==1,(path,old[:60],s.count(old))
    s=s.replace(old,new)
    s=re.sub(r'^updated: "[\d-]+"','updated: "2026-12-24"',s,count=1,flags=re.M)
    open(path,'w',encoding='utf-8',newline='').write(s)
sub(G+'docs-platform/project-suite-scope/mybizz-schema-impact.md'," Each scope lists the columns it applies where it applies fewer than all.","")
sub(R+'audit-state.md','R8, open: remove the sentence "Each scope lists the columns it applies where it applies fewer than all." from section 2 of `mybizz-schema-impact.md`. The scope documents it speaks of are retired and every product applies its tables whole. Recommendation: yes.',
 'No removal request is open.\n\n- R8: David approved 2026-12-24; the sentence on columns listed in each scope removed from section 2 of `mybizz-schema-impact.md` (`tools/b26.py`).')
sub(R+'remediation-log.md',"one test added for f-080 rule 9; two rule numbers corrected | Mgmt test files | `fcheck.py`: 1,636 tests, no rule without a test |",
 "one test added for f-080 rule 9; two rule numbers corrected | Mgmt test files | `fcheck.py`: 1,636 tests, no rule without a test |\n| 56 | `mybizz-schema-impact` spoke of columns listed in scope documents that are retired | Sentence removed, approved by David on 2026-12-24 (removal R8; `tools/b26.py`) | `mybizz-schema-impact` | `mb-doc-check.py` on global |")
print('done')
