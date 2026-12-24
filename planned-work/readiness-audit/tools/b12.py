from ed import *
P=PL('mb-2-subs')+'features/mb-2-subs-f-051/'
apply([
(P+'scope.md','a member with none is invoiced on the day of the upload.','a member with none is invoiced on the day of the upload. Before an upload the team member confirms that these members already agreed to the client\'s terms and to renewal.'),
(P+'specification.md','`import_members(file, mapping, marketing_consent)` runs as','`import_members(file, mapping, marketing_consent, terms_confirmed)` is refused `confirmation_needed` unless the team member has ticked that these members already agreed to the client\'s terms and to renewal; the confirmation, with the user and time, goes to the activity log (f-001). It runs as'),
(P+'specification.md','An upload records no acceptance and does not fire','An upload records no f-026 acceptance for a member and does not fire'),
(P+'specification.md','| File, mapping, `marketing_consent` | Task id | `not_allowed`,','| File, mapping, `marketing_consent`, `terms_confirmed` | Task id | `confirmation_needed`, `not_allowed`,'),
])
s=open(P+'tests.md',encoding='utf-8').read()
n=max(map(int,re.findall(r'^\| f-051-AT-(\d+)',s,re.M)))
last=[l for l in s.split('\n') if l.startswith('| f-051-AT-')][-1]
apply([(P+'tests.md',last+'\n',last+f'\n| f-051-AT-{n+1} | A valid file; the confirmation not ticked | Upload it | `confirmation_needed`; no contact or membership is made | 10 | SC |\n')])
