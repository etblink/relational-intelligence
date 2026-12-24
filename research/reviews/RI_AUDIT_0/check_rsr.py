"""Synthetic arithmetic examples from RSR-17,22 and a belief-game identity."""
from itertools import combinations, product
from collections import defaultdict

def require(v):
    if not v:
        raise ValueError('counterexample')

def row(h):
    k,s,d=h
    prev=0
    out=[(0,1,0,1)[k], (1,0,0,1)[k]]
    for a in (0,1,0):
        b=d & prev
        out.append((b,a) if s else (a,b))
        prev=a
    return out

worlds=list(product(range(4),range(2),range(2)))
truth=row((0,1,1))
sizes=[sum(row(w)[:i]==truth[:i] for w in worlds) for i in range(6)]
require(sizes==[16,8,4,4,2,1])
print('RSR17',truth,sizes)
for h in worlds:
    require(sum(row(h)==row(w) for w in worlds)==1)
print('RSR17 full table injective for',len(worlds))
print('E2-only routing/coupling fiber sizes',
      sorted({sum(row((0,s,d))[-1]==r for s,d in product(range(2),repeat=2))
              for r in {row(w)[-1] for w in worlds}}))

def orbit(x):
    return min(tuple(sorted((s*i+t)%12 for i in x)) for t in range(12) for s in [-1,1])
def sig(x):
    return tuple(sum((i+d)%12 in x for i in x) for d in range(12))
def triple(x):
    return sum((i+s)%12 in x and (i+4*s)%12 in x for i in x for s in (-1,1))
a,b=(0,1,4,6),(0,1,3,7)
require(sig(a)==sig(b) and orbit(a)!=orbit(b) and (triple(a),triple(b))==(1,0))
print('RSR22',sig(a),orbit(a),orbit(b),triple(a),triple(b))
for k in range(3,7):
    groups=defaultdict(set)
    for x in combinations(range(12),k):
        groups[sig(x),triple(x)].add(orbit(x))
    collisions=[sorted(g) for g in groups.values() if len(g)>1]
    print('size',k,'ambiguous signatures',len(collisions),'example',collisions[:1])

# Every two-world, two-action deterministic binary-output transition law.
# Goal = know original world. State stores both current and original bits.
def successors(b,q,law):
    cells=defaultdict(set)
    for initial,now in b:
        nxt,y=law[2*now+q]
        cells[y].add((initial,nxt))
    return frozenset(frozenset(v) for v in cells.values())

pairs=list(product(range(2),repeat=2))
beliefs=[frozenset(x) for n in range(1,5) for x in combinations(pairs,n)]
goal={b for b in beliefs if len({a for a,_ in b})==1}
hist=defaultdict(int)
for law in product(pairs,repeat=4):
    rules=[(successors(b,q,law),b) for b in beliefs for q in range(2)]
    def win(b,k):
        if b in goal:
            return True
        return k>0 and any(all(win(v,k-1) for v in successors(b,q,law)) for q in range(2))
    reached=goal.copy()
    for k in range(4):
        require(reached=={b for b in beliefs if win(b,k)})
        hist[k]+=len(reached)
        reached|={b for prem,b in rules if prem<=reached}
print('policy/closure matches',256*15*4,'sum of winning sizes by horizon',dict(hist))
