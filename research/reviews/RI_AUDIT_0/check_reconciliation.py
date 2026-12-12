"""Reconcile the R4 scope and RSR-29 fixed-request correction."""
from itertools import combinations,product
from collections import defaultdict
def check(ok):
    if not ok:
        raise ValueError('disagreement')
def rep(x):
    return min(tuple(sorted((s*i+t)%12 for i in x)) for t in range(12) for s in [-1,1])
def sig(x):
    return tuple(sum((i+d)%12 in x for i in x) for d in range(12))
def tri(x,a,b):
    return sum((i+s*a)%12 in x and (i+s*b)%12 in x for i in x for s in [-1,1])
classes=defaultdict(set)
for k in range(1,12):
    for x in combinations(range(12),k):
        classes[sig(x)].add(rep(x))
multi=[g for g in classes.values() if len(g)>1]
one=sum(len({tri(x,1,4) for x in g})==len(g) for g in multi)
full=sum(len({tuple(tri(x,a,b) for a,b in product(range(12),repeat=2)) for x in g})==len(g) for g in multi)
print('RSR22 homometric groups, resolved by W, full triples',len(multi),one,full)
check((len(multi),one,full)==(23,14,23))
h=[w for w in product(range(2),repeat=3) if sum(w)%2]
for a,m in product(range(2),repeat=2):
    check({a^m^k^b^e for k,b,e in h}=={a^m^1})
    check(all((a^m^b^e)==(a^m^1^k) for k,b,e in h))
print('common known request zero, action zero', [b^e for k,b,e in h])
