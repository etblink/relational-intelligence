"""Follow-up after the first transfer calculation. See BOUNDARY.md."""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
import json
import study as s

if not __debug__:
    raise SystemExit('Assertions required')
rows = list(s.menu())
prior = json.loads(Path('results.json').read_bytes())
a, b = s.T, 90
full = s.distances(rows)
opposed = [j for j,(_,g) in enumerate(rows) if g[a]*g[b]<0]
assert len(opposed)==4
# On free ties choose an order permitted by both. Split the four conflicts.
answers=[]
for j,(_,g) in enumerate(rows):
    pick = g[b] if j in opposed[:2] else g[a] or g[b]
    answers.append(1 if pick>=0 else -1)
bad = {i:[j for j,((_,g),act) in enumerate(zip(rows,answers,strict=True))
           if g[i]*act<0] for i in s.ALL}
live = {i:v for i,v in bad.items() if len(v)<=2}
assert a in live and b in live
example=prior['transfer']['examples']['strict_false_challenge_after_two_errors']
g=s.gaps(example['pair'],example['c'],example['terms'])
assert g[a]<0<g[b]
new = (0,1,2,3,0,0,0)
single = s.gaps(s.m.TRAIN[0],4,new[1:])
expanded=s.distances(rows+[(new,single)])
chosen=rows[:486]+[rows[486+j] for j in prior['design']['chosen']]
grouped={}
for teacher in s.TEACHERS:
    acts = [(1 if g[teacher]>=0 else -1)*(1 if j<486 else -1)
            for j,(_,g) in enumerate(chosen)]
    grouped[teacher]=s.fit(chosen,acts)
print(json.dumps(dict(oppositions=opposed,full_min=min(full.values()),
                      below_five=[[i,j,n] for (i,j),n in full.items() if n<5],
                      shared_record=''.join('B' if x==1 else 'C' for x in answers),
                      one_error_fit=s.fit(rows,answers),two_error_fit=live,
                      later_case=example,new_question=new,new_gaps64=[single[a],single[b]],
                      expanded_minimum=min(expanded.values()),grouped_flip_fits=grouped),indent=2))
