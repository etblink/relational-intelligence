"""Independent column enumeration, exact covariance checks and bottom-up minimax."""
from itertools import combinations, combinations_with_replacement, product
from collections import Counter, defaultdict
from pathlib import Path
from fractions import Fraction
from math import comb
import json

ROOT = Path(__file__).resolve().parent
R = json.loads((ROOT/'results.json').read_text())
PREV = json.loads((ROOT/'../hidden_incidence/results.json').read_text())
I = range(6)
SUP = {m:frozenset(i for i in I if m & (1<<i)) for m in range(1,64)}
TESTS = {(n,frozenset(rows)) for _,_,n,rows in PREV['critical_pairs']}
UPPER = list(combinations_with_replacement(I,2))


def generate(cap=(2,)*6,chosen=()):
    i = next((i for i,n in enumerate(cap) if n), None)
    if i is None:
        yield tuple(sorted(chosen))
        return
    eligible = [m for m,s in SUP.items() if i in s and all(cap[j] for j in s)]
    for batch in combinations_with_replacement(eligible,cap[i]):
        remaining = tuple(cap[j]-sum(j in SUP[m] for m in batch) for j in I)
        if min(remaining)>=0:
            yield from generate(remaining,chosen+batch)


def safe(columns):
    supports = {SUP[m] for m in columns} | {frozenset()}
    return not any(target <= frozenset().union(*s)
                   for n,target in TESTS for s in product(supports, repeat=2-n))


def signatures(layout,i,g):
    # Calculate actual post-intervention covariance by multiplying D diag(v) D^T.
    # Subtract unperturbed matrix. Compare with sum/one of support outer products.
    rows = [[int(j in SUP[m]) for m in layout] for j in I]
    active = [p for p,x in enumerate(rows[i]) if x]
    def changed(selected):
        return tuple(sum(x*y*(1+int(a in selected)) for a,(x,y) in enumerate(zip(rows[j],rows[k]))) - g[l]
                     for l,(j,k) in enumerate(UPPER))
    both = changed(set(active))
    one = [changed({p}) for p in active]
    assert both == tuple(x+y for x,y in zip(*one))
    for p,s in zip(active,one):
        assert s == tuple(int(j in SUP[layout[p]] and k in SUP[layout[p]]) for j,k in UPPER)
    # The pair of supports can be computed from the changed covariance
    # using the same degree-two reconstruction argument as in ME-05.
    return [{both},set(one)]


def depth(group, mode, full, g):
    n=len(group)
    if n==1:
        return 0
    sets = {i:[signatures(x,i,g)[mode] for x in group] for i in I}
    table = {}
    for size in range(1,n+1):
        for ids in combinations(range(n),size):
            layouts = [group[j] for j in ids]
            if len(layouts)==1 or (not full and (not any(map(safe,layouts)) or safe(set().union(*layouts)))):
                table[ids]=0
                continue
            best=[]
            for i in I:
                values=set().union(*(sets[i][j] for j in ids))
                buckets=[tuple(j for j in ids if v in sets[i][j]) for v in values]
                if all(s in table and table[s] is not None for s in buckets):
                    best.append(1+max(table[s] for s in buckets))
            table[ids]=min(best) if best else None
    return table[tuple(range(n))]


groups=defaultdict(list)
seen=set()
for layout in generate():
    assert layout not in seen
    seen.add(layout)
    rows=[{p for p,m in enumerate(layout) if i in SUP[m]} for i in I]
    assert all(len(s)==2 for s in rows)
    g=tuple(len(rows[j]&rows[k]) for j,k in UPPER)
    groups[g].append(layout)
assert len(seen)==R['incidence']['layouts']==PREV['counts']['layouts']
assert len(groups)==R['incidence']['classes']==PREV['counts']['classes']
hist=Counter()
for g,group in groups.items():
    # Output replacement is a projection of G, and uniform variance change
    # gives 2G. Both are common to all members of a covariance class.
    depths=tuple(depth(group,m,t,g) for m in range(2) for t in (False,True))
    hist[depths]+=1
assert hist == {tuple(h['depths']):h['classes'] for h in R['incidence']['histogram']}
assert sum(n for k,n in hist.items() if k[0])==PREV['counts']['decision_queries_needed_classes']
assert sum(n for k,n in hist.items() if k[1])==PREV['counts']['ambiguous_classes']

# Direct best responses: compare two action payoffs when the opponent plays C
# (3+3w versus 5) or D (5w versus 1+w).
games=R['games']
for w_string,actual in games['pure_equilibria'].items():
    w=Fraction(w_string)
    br={'C': ('C' if 3+3*w>=5 else '')+('D' if 5>=3+3*w else ''),
        'D': ('C' if 5*w>=1+w else '')+('D' if 1+w>=5*w else '')}
    assert actual==[a+b for a,b in product('CD',repeat=2) if a in br[b] and b in br[a]]
for row in games['repeated_grim']:
    assert row['sustainable']==(Fraction(row['delta'])>=Fraction(1,2))
# Explicit payoff pairs for no-help and help. Only strict choices for learned rules.
patterns=Counter()
ref={}
for c,b,r,k in product((1,2),range(4),range(4),range(4)):
    payoffs=[(0,0),(-c+r+k,b)]
    own=[p[0] for p in payoffs]
    joint=[sum(p) for p in payoffs]
    if len(set(own))==len(set(joint))==2:
        sig=(own.index(max(own)),joint.index(max(joint)),1)
        ref[c,b,r,k]=sig
        patterns[sig]+=1
assert patterns=={tuple(x['answers']):x['count'] for x in games['fingerprints']}
assert len(ref)==games['non_tie_questions']
assert games['minimum']==2 and len(patterns)==3 and max(map(lambda x:len(set(x)),patterns))==2
assert games['pairs']==patterns[0,0,1]*patterns[0,1,1]
selected=[ref[tuple(q['question'])] for q in games['selected']]
assert selected==[tuple(q['answers']) for q in games['selected']]
assert len(set(zip(*selected)))==3
assert tuple(games['bonus_control']['answers'])==ref[tuple(games['bonus_control']['question'])]
print('Verified independent layout enumeration, covariance responses, minimax depths and game comparisons.')
