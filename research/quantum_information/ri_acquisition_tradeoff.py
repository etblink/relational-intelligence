"""Finite GF(2) memory/acquisition/loss tradeoff; exact synthetic comparison."""
from itertools import combinations
from random import Random
from collections import Counter
import json

N=5; SIZE=1<<N; ZERO=frozenset([0]); SEEDS=(20261227,20261228); CASES=40

def span(rows):
    s=ZERO
    for r in rows:
        if r not in s:s=s|frozenset(x^r for x in s)
    return s

def dim(s):return len(s).bit_length()-1

def key(s):return dim(s),tuple(sorted(s))

def spaces():
    seen={ZERO};todo=[ZERO]
    for s in todo:
        for v in range(1,SIZE):
            if v not in s:
                t=s|frozenset(x^v for x in s)
                if t not in seen:seen.add(t);todo.append(t)
    return sorted(seen,key=key)

SP=spaces(); assert len(SP)==374

def basis(s):
    b=[];w=ZERO
    for r in sorted(s):
        if r not in w:b.append(r);w=span(b)
    return b

def covers(w,c):
    s,t=c; return set(t)<=span(tuple(w)+tuple(s))

def oracle(w,c):
    s,t=c; rows=basis(w)+list(s)
    # Directly enumerate every difference vector, without span/containment.
    return not any(all((r&x).bit_count()%2==0 for r in rows) and
                   any((r&x).bit_count()%2 for r in t) for x in range(SIZE))

def solve(old,hard,soft,lib,k,B):
    assert dim(old)<=k and all(covers(old,c) for c in hard)
    allowed=[w for w in SP if dim(w)<=k and all(covers(w,c) for c in hard)]
    value={w:sum(v for c,v in soft if covers(w,c)) for w in allowed}
    choices=[];all_access=span(tuple(old)+tuple(r for r,c in lib))
    # Enumerate finite dictionary subsets; optimize over all feasible linear codes.
    def option(ids,append=False):
        avail=span(tuple(old)+tuple(lib[i][0] for i in ids))
        cost=sum(lib[i][1] for i in ids)
        valid=[w for w in allowed if w<=avail and (not append or old<=w)]
        w=min(valid,key=lambda w:(-value[w],key(w)))
        return (value[w],cost,w,ids)
    for n in range(len(lib)+1):
        for ids in combinations(range(len(lib)),n):
            if sum(lib[i][1] for i in ids)<=B:choices.append(ids)
    def order(o):return (-o[0],o[1],key(o[2]),o[3])
    opts=[option(ids) for ids in choices]
    exact=min(opts,key=order); append=min((option(ids,True) for ids in choices),key=order)
    keep=(value[old],0,old,()); g=option(())
    # Positive immediate weighted gain per cost, after best possible recode.
    while True:
        cand=[]
        for i,(_,cost) in enumerate(lib):
            if i in g[3] or g[1]+cost>B:continue
            q=option(tuple(sorted(g[3]+(i,))))
            if q[0]>g[0]:cand.append((q,i,cost))
        if not cand:break
        from fractions import Fraction
        g=min(cand,key=lambda z:(-Fraction(z[0][0]-g[0],z[2]),order(z[0])))[0]
    # All budgets 0..B, all memory dimensions >= old dimension; Pareto over (cost,dim,loss).
    # For each feasible acquisition subset, include every allowed recode (not only best value).
    triples=set(); possible=[False]*len(soft)
    for ids in choices:
        avail=span(tuple(old)+tuple(lib[i][0] for i in ids));cost=sum(lib[i][1] for i in ids)
        for w in allowed:
            if w<=avail:
                triples.add((cost,dim(w),sum(v for c,v in soft)-value[w]))
                for j,(c,v) in enumerate(soft):possible[j]|=covers(w,c)
    frontier=sorted(t for t in triples if not any(u!=t and all(a<=b for a,b in zip(u,t)) for u in triples))
    for o in (keep,append,g,exact):
        v,cost,w,ids=o
        assert cost<=B and dim(w)<=k and w<=span(tuple(old)+tuple(lib[i][0] for i in ids))
        assert all(oracle(w,c) for c in hard)
        assert v==sum(v for c,v in soft if oracle(w,c))
        assert (cost,dim(w),sum(v for c,v in soft)-o[0]) in triples
    assert exact[0]>=max(append[0],g[0],keep[0])
    reasons=Counter()
    for j,(c,v) in enumerate(soft):
        if oracle(exact[2],c):reasons['covered']+=1
        elif not oracle(all_access,c):reasons['dictionary_inaccessible']+=1
        elif not possible[j]:reasons['resource_blocked']+=1
        else:reasons['joint_tradeoff']+=1
    return dict(keep=keep,append=append,greedy=g,exact=exact,frontier=frontier,reasons=reasons)

# Controls: complementarity, recoding, inaccessible, resource-blocked, joint tradeoff.
old=span([1]); hard=[((),(1,))]
r=solve(old,hard,[(((),(6,)),9)],[(2,1),(4,1)],2,2)
assert r['greedy'][0]==0 and r['exact'][0]==9 and r['exact'][1]==2
r=solve(old,[((2,),(1,))],[(((1,),(2,)),7)],[(2,2)],1,2)
assert r['append'][0]==0 and r['exact'][0]==7 and r['exact'][2]==span([3])
r=solve(old,hard,[(((),(4,)),1)],[(2,1)],2,2);assert r['reasons']['dictionary_inaccessible']==1
r=solve(old,hard,[(((),(2,)),1)],[(2,3)],2,2);assert r['reasons']['resource_blocked']==1
r=solve(old,hard,[(((),(2,)),3),(((),(4,)),1)],[(2,1),(4,1)],2,2)
assert r['reasons']=={'covered':1,'joint_tradeoff':1}

out=[]
for seed in SEEDS:
    rng=Random(seed);tot=Counter();reasons=Counter();frontier_sizes=Counter()
    for case in range(CASES):
        old=span(rng.sample(range(1,SIZE),2));k=dim(old)+(case%2);B=2+case%3
        # Hard queries already recoverable without new measurements.
        hard=[]
        for _ in range(2):
            s=tuple(rng.sample(range(1,SIZE),1)); t=(rng.choice(sorted(span(tuple(old)+s)-{0})),);hard.append((s,t))
        soft=[((tuple(rng.sample(range(1,SIZE),rng.randrange(3))),tuple(rng.sample(range(1,SIZE),rng.randint(1,2)))),rng.randint(1,9)) for _ in range(4)]
        # Restricted dictionary, not a free query oracle.
        lib=[(r,rng.randint(1,3)) for r in rng.sample(range(1,SIZE),4)]
        r=solve(old,hard,soft,lib,k,B);total=sum(v for c,v in soft)
        tot['available_value']+=total
        for p in ('keep','append','greedy','exact'):
            v,c,w,ids=r[p];tot[p+'_loss']+=total-v;tot[p+'_cost']+=c;tot[p+'_bits']+=dim(w)
        tot['exact_beats_greedy']+=r['exact'][0]>r['greedy'][0]
        tot['exact_beats_append']+=r['exact'][0]>r['append'][0]
        tot['exact_beats_keep']+=r['exact'][0]>r['keep'][0]
        reasons.update(r['reasons']);frontier_sizes[len(r['frontier'])]+=1
    out.append(dict(seed=seed,cases=CASES,totals=dict(tot),reasons=dict(reasons),frontier_sizes=dict(sorted(frontier_sizes.items()))))
print(json.dumps(dict(controls=5,subspaces=len(SP),streams=out),indent=2))
