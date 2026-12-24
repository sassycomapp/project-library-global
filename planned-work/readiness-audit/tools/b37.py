import re
from ed import *
S=PL('mb-3-cs')+'docs-standard-local/'
s=open(S+'integration-architecture.md',encoding='utf-8').read()
old=s[s.index('### Scheduled\n')+len('### Scheduled\n'):s.index('### On event')]
assert old.count('| Task | Module | Schedule | Purpose |')==1
apply([
(S+'integration-architecture.md',old,"\nEvery App 3 carries the scheduled tasks of [[[default:specifications-global/spec-client-app-and-deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md) section 6 and of `mb-3-cs-architecture-reference.md` section 2, which give each task's schedule and feature. Schedules run in UTC; a task that depends on the business's local date or time runs hourly and acts once per local date.\n\n"),
(S+'scaffold-spec.md',"the schedule is in `integration-architecture.md` (Background Tasks).","the schedules are in `spec-client-app-and-deploy` section 6 and `mb-3-cs-architecture-reference.md` section 2."),
])
