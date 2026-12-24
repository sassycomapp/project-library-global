# Answers from David 2026-12-24: question 17 yes, question 18 no (sign-in needed), removals R6 and R7 approved
from ed import *
S=SF+'f-041/'; U=PL('mb-2-subs')+'features/mb-2-subs-f-050/'
apply([
# 17: the collection email states how long the order is kept
(S+'scope.md',"with the address and opening times)","with the address, opening times and the date the order is kept until)"),
(S+'specification.md',"with the location's address and the `collection_instructions` of `selling_settings`.","with the location's address, the `collection_instructions` of `selling_settings` and the date the order is kept until (`ready_at` plus `selling_settings.collection_days`)."),
(S+'tests.md',"\"Ready for collection\" email with address and instructions","\"Ready for collection\" email with address, instructions and the kept-until date"),
# 18: a member discount needs sign-in
(SF+'f-040/specification.md',"so a typed email never unlocks a segment price)","so a typed email never unlocks a segment price or a member discount)"),
(SF+'f-040/specification.md',"`fn(order.contact)` returning a percentage; with none registered, no discount.","`fn(contact)` returning a percentage; with none registered, or no contact, no discount."),
(U+'scope.md',"and a percentage off the client's discountable products.","and a percentage off the client's discountable products. The product discount applies only when the member is signed in, or on an order a team member builds for the member."),
(U+'specification.md',"and f-040 `add_line` applies it to discountable variants (f-038).","and f-040 `add_line` applies it to discountable variants (f-038), online only for a signed-in member and on a team member's order for the order's contact."),
('/mnt/c/data-mybizz-mgt/business/mybizz-subs/mb-2-subs-feature-list.md',"- Each member receives the plan's product discount automatically.","- Each member receives the plan's product discount automatically when signed in, and on orders the team builds for the member."),
# R6
(PL('mb-4-ecom')+'docs-local/mb-4-ecom-feature-list.md',"tracking updates arrive automatically, are emailed to the customer and show in the customer portal;","the customer is emailed the tracking link, and tracking updates arrive automatically and show in the customer portal;"),
# R7
(D+'dev-mb-4-ecom/README.md',"**Status: not commenced.** Real scaffolding exists (a `register-local.md` in the docs repo,\nreal `client_code/`/`server_code/`/`theme/` folders in the code repo, a real `anvil.yaml`),\nbut development has not started — the code repo contains only one real Python file.\n\nOnce development begins, this project will follow the same configuration pattern as `mb-3-cs`\n— see `mb4ecom-config.yaml` for the exact current state of every config item.","**Status: not commenced.** Project documents are in `mb-4-ecom-project-library`; the code\nrepository `mb-4-ecom-app1` holds scaffolding only."),
])
p=U+'tests.md'; s=open(p,encoding='utf-8',newline='').read()
rows=[l for l in s.split('\n') if l.startswith('| f-050-AT-')]
last=rows[-1]; assert 'f-050-AT-21' in last and 'f-050-AT-22' not in s
apply([(p,last,last+"\n| f-050-AT-22 | A guest who types a member's email at checkout | Add a discountable product | No member discount | 3 | SC |")])
