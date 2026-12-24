# Answers from David 2026-12-24: question 16 the lowest price wins; question 19 sign-in is needed
from ed import *
S=SF+'f-031/'; E=PL('mb-4-ecom')+'features/mb-4-ecom-f-064/'
def add_test(path, last_id, row):
    s=open(path,encoding='utf-8',newline='').read()
    last=[l for l in s.split('\n') if l.startswith('| '+last_id+' |')]
    assert len(last)==1 and row.split('|')[1].strip() not in s
    apply([(path,last[0],last[0]+'\n'+row)])
apply([
(E+'scope.md',"discounts apply to the price that results.","discounts apply to the price that results. A public sale is not taken off a price-list price: it is worked from the base price, and the customer pays the lower of the two."),
(S+'scope.md',"is offered beside the service's own payment option.","is offered beside the service's own payment option. Both are offered only to a signed-in customer, or on a booking a team member makes for the customer, so a typed email never uses another person's sessions."),
(S+'specification.md',"it returns an alternative (`package` with the package, `membership` with the remaining allowance) or nothing.","it returns an alternative (`package` with the package, `membership` with the remaining allowance) or nothing. The rules are called only for a signed-in customer (`contact` is that customer) or for a booking a team member makes (the booking's contact); for a visitor who is not signed in no alternative is offered, and `create_booking` refuses `invalid` a booking that asks for one."),
])
add_test(E+'tests.md','f-064-AT-18',"| f-064-AT-19 | A £100 product, £80 on a signed-in customer's price list; a live 25% public sale | View the product; set the list price to £70 and view again | £75, then £70; never £60 | 5 | BR |")
add_test(S+'tests.md','f-031-AT-36',"| f-031-AT-37 | A visitor not signed in, typing the email of a customer with a package or membership | Book a covered service | No package or membership option; a booking asking for one is refused | 15 | SC |")
