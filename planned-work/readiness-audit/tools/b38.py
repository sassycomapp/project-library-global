from ed import *
L=PL('mb-3-cs'); W="`spec-client-app-and-deploy` section 6 and `mb-3-cs-architecture-reference.md` section 2"
apply([
(L+'adr-local/adr-blank-client-template.md',"| The schedule of `integration-architecture.md` (Background Tasks), calling","| The schedules of "+W+", calling"),
(L+'docs-standard-local/software-requirements-specification.md',"- Background task schedule: `integration-architecture.md` (Background Tasks).","- Background task schedules: "+W+"."),
(L+'docs-standard-local/observability-requirements.md',"The tasks and their schedules are in `integration-architecture.md` (Background Tasks)","The tasks and their schedules are in "+W),
])
