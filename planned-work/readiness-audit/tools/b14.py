from ed import *
P=PL('mb-2-subs')+'features/mb-2-subs-f-051/'
NOTE="For box plans: boxes for time already paid follow the billing dates. Example, for a monthly plan: a customer uploaded on 10 January and paid up to 31 March gets boxes on 1 February and 1 March. The January box is taken as already sent."
apply([
(P+'specification.md','An upload records no f-026 acceptance for a member',f'The upload screen shows this notice at every upload, above the confirmation, in the reader\'s language (all five languages): "{NOTE}" An upload records no f-026 acceptance for a member'),
])
s=open(P+'tests.md',encoding='utf-8').read()
n=max(map(int,re.findall(r'^\| f-051-AT-(\d+)',s,re.M)))
last=[l for l in s.split('\n') if l.startswith('| f-051-AT-')][-1]
apply([(P+'tests.md',last+'\n',last+f'\n| f-051-AT-{n+1} | A client with a box plan | Open the member upload, upload, then open it again | The notice about boxes for paid-ahead time shows above the confirmation each time | 10 | LG |\n')])
