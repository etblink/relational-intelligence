"""Follow-up. Derive wider-menu disagreements with no additional demonstrations."""
from itertools import combinations, product
from fractions import Fraction
from pathlib import Path
import json

if not __debug__:
    raise SystemExit("Assertions required")
data = json.loads(Path('results.json').read_bytes())
a = list(combinations(product((1,3,5),(1,2,4)),2))
test = list(combinations(product((1,3,5,7),(3,5,6,7)),3))
wide = list(combinations(product(range(1,8),repeat=2),2))


def order(row, d, k, sign):
    def key(i):
        q,c = row[i]
        return -Fraction(q**d,c**k), sign*c, -q, i
    return tuple(sorted(range(len(row)), key=key))


def follow(fit):
    d = fit['d']
    earlier = fit['observations']['menu_A']
    final = fit['observations']['final']
    optimum = [fit['rules'][str(k)]['optimal'] for k in earlier]
    disputes = []
    for p in wide:
        preferred = {order(p,d,k,1)[0] for k in final}
        if len(preferred)>1:
            (q,c),(r,b) = p
            disputes.append(dict(pair=p, gap8=abs(q*b-r*c),
                                 low=order(p,d,min(final),1)[0],
                                 high=order(p,d,max(final),1)[0]))
    observations = a + [s['pair'] for s in fit['probes']]
    fits = [(k,sign) for k in range(3*d+1) for sign in (1,-1)
            if all(order(p,d,k,sign)==order(p,1,1,1) for p in observations)]
    assert [k for k,s in fits if s==1]==final
    predictions = [{order(t,d,k,s) for k,s in fits} for t in test]
    return dict(d=d, before_probe_min_optimal=min(optimum), wide_pairs=len(wide),
                disputes=disputes, count=len(disputes),
                strict=sum(x['gap8']>0 for x in disputes),
                largest=max(disputes,key=lambda x:x['gap8'], default=None),
                alternate_ties=dict(compatible=fits, complete=sum(len(x)==1 for x in predictions),
                                    first=sum(len({o[0] for o in x})==1 for x in predictions)))


print(json.dumps([follow(f) for f in data['fits']],indent=2))
