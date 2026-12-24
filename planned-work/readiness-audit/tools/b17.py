from ed import *
P=PL('mb-2-subs')+'features/mb-2-subs-f-051/specification.md'
apply([
(P,"`metadata.membership_id`.\n","`metadata.membership_id` and `metadata.browser_language`.\n"),
(P,"and the member emailed the link to set a password for the customer portal (f-025).","and a member with no Customer account is given one with f-001 `create_customer_account(contact_id, browser_language)`, which emails the link to set a password for the customer portal (f-025)."),
])
