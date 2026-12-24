from ed import *
E=PL('mb-4-ecom')
def f(n,k='specification'): return E+f'features/mb-4-ecom-f-0{n}/{k}.md'
apply([
(f('59'),"saving texts are in the visitor's language (f-006)","saving texts are in the business language (f-006)"),
(f('60'),"Cart texts in the visitor's language (f-006)","Cart texts in the business language (f-006)"),
(f('61'),"`order_and_pay` in the visitor's language (f-037","`order_and_pay` in the language of the page (f-037"),
(f('61'),"The page in the visitor's language (f-006); Stripe's page in the browser's language.","The page in the business language (f-006); Stripe Checkout in the language of the screen that opens it (f-006)."),
(f('61','tests'),"| Visitor language German |","| Business language German |"),
(f('62'),"Filter labels and fixed texts in the visitor's language (f-006)","Filter labels and fixed texts in the business language (f-006)"),
(f('64'),"refusals and fixed texts in the visitor's language (f-006)","refusals and fixed texts in the business language (f-006)"),
(f('69'),"(\"View all\") in the visitor's language (f-006)","(\"View all\") in the business language (f-006)"),
(f('69','tests'),"| Visitor language Italian |","| Business language Italian |"),
])
