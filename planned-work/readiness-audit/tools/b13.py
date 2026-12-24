from ed import *
P=PL('mb-2-subs')+'features/mb-2-subs-f-051/'
apply([
(P+'scope.md',"creates that period's box order, reserving stock at once;","creates that period's box order, reserving stock at once, including a period an uploaded member paid for ahead;"),
(P+'specification.md','raises no invoice for a period starting on or before it; otherwise','raises no invoice for a period starting on or before it. For a `box` plan the same task calls `create_box_order` (1.5 step 1) for each prepaid period still to start: the start dates are counted back from the day after `paid_up_to` in the plan\'s intervals, and those on or after the day of the upload each get a box. Otherwise'),
])
s=open(P+'tests.md',encoding='utf-8').read()
n=max(map(int,re.findall(r'^\| f-051-AT-(\d+)',s,re.M)))
last=[l for l in s.split('\n') if l.startswith('| f-051-AT-')][-1]
apply([(P+'tests.md',last+'\n',last+f'\n| f-051-AT-{n+1} | An uploaded member of a monthly box plan, paid up to 31 March, uploaded on 10 January | Run `bill_manual_memberships` daily to 1 April | Box orders are made on 1 February and 1 March with no invoice; the first invoice is on 1 April | 8, 10 | LG |\n')])
