"""Exact finite anticipation and repair under side-information withdrawal."""
from itertools import combinations
from random import Random
from collections import Counter
import json

N=5; Z=frozenset((0,)); SEEDS=(20270105,20270106); CASES=40

def span(rows):
    s=Z
    for r in rows:
        if r not in s:s=s|frozenset(v^r for v in s)
    return s

def dim(s):return len(s).bit_length()-1

def key(s):return dim(s),tuple(sorted(s))

def spaces():
    seen={Z};todo=[Z]
    for s in todo:
        for r in range(1,1<<N):
            if r not in s:
                t=span((*s,r))
                if t not in seen:seen.add(t);todo.append(t)
    return sorted(seen,key=key)

SP=spaces();assert len(SP)==374

def covers(w,contexts):
    return all(set(t)<=span((*w,*s)) for s,t in contexts)

def oracle(w,contexts):
    # Difference-vector check in the original five-bit state space.
    for s,t in contexts:
        for x in range(1<<N):
            if all((r&x).bit_count()%2==0 for r in (*w,*s)) and any((r&x).bit_count()%2 for r in t):return False
    return True

def subsets(lib,B):
    return sorted((sum(lib[i][1] for i in ids),ids) for j in range(len(lib)+1) for ids in combinations(range(len(lib)),j) if sum(lib[i][1] for i in ids)<=B)

def analyze(A,initial,scenarios,lib,B,extra=1):
    initial_codes=[w for w in SP if w<=A and covers(w,initial)]
    assert initial_codes
    m=dim(initial_codes[0]);k=min(N,m+extra)
    choices=[w for w in initial_codes if dim(w)<=k]
    eligible=[[w for w in SP if dim(w)<=k and covers(w,c)] for c in scenarios]
    affordable=subsets(lib,B)
    cache={}
    def feasible(j,a):
        token=(j,a)
        if token not in cache:cache[token]=next((w for w in eligible[j] if w<=a),None)
        return cache[token]
    def repair(w,j):
        for cost,ids in affordable:
            a=span((*w,*(lib[i][0] for i in ids)))
            v=feasible(j,a)
            if v is not None:return cost,ids,v
        return None
    records={w:tuple(repair(w,j) for j in range(len(scenarios))) for w in choices}
    def rank(w):
        r=records[w];return sum(x is None for x in r),sum(x[0] for x in r if x is not None),dim(w),key(w)
    methods={'present':initial_codes[0], 'anticipatory':min((w for w in choices if dim(w)==m),key=rank), 'extra_allowed':min(choices,key=rank)}
    out={}
    for name,w in methods.items():
        assert oracle(w,initial) and w<=A
        reasons=Counter()
        for j,c in enumerate(scenarios):
            r=records[w][j]
            # Independent truth-table check of cheapest acquisition, all affordable subsets.
            # For selected policies only; search candidate codes by direct oracle, not row containment coverage.
            oracle_eligible=[v for v in SP if dim(v)<=k and oracle(v,c)]
            assert oracle_eligible==eligible[j]
            first=next(((cost,ids) for cost,ids in affordable if any(v<=span((*w,*(lib[i][0] for i in ids))) for v in oracle_eligible)),None)
            assert first==(r[:2] if r is not None else None)
            if r is not None:
                cost,ids,v=r;assert v<=span((*w,*(lib[i][0] for i in ids))) and oracle(v,c) and dim(v)<=k
                reasons['zero_cost' if cost==0 else 'paid_repair']+=1
            else:
                full=span((*w,*(q for q,cost in lib)))
                reasons['inaccessible' if not oracle(full,c) else 'resource_blocked']+=1
        out[name]=dict(bits=dim(w),blocked=rank(w)[0],cost=rank(w)[1],**reasons)
    assert rank(methods['extra_allowed'])<=rank(methods['anticipatory'])<=rank(methods['present'])
    return out

def controls():
    # Equal-dimensional lifts, distinct withdrawal behavior.
    r=analyze(span([1,2]),[((1,),(3,))],[( ((),(3,)), )],[(1,1)],1)
    assert r['present']['cost']==1 and r['anticipatory']['cost']==0 and r['anticipatory']['bits']==1
    # No reacquisition: present lift loses access, anticipatory lift avoids loss.
    r=analyze(span([1,2]),[((1,),(3,))],[( ((),(3,)), )],[],0)
    assert r['present']['inaccessible']==1 and r['anticipatory']['blocked']==0
    # Target was entirely supplied: a spare retained bit protects it.
    r=analyze(span([1]),[((1,),(1,))],[( ((),(1,)), )],[],0)
    assert r['present']['blocked']==r['anticipatory']['blocked']==1 and r['extra_allowed']['blocked']==0 and r['extra_allowed']['bits']==1
    # Accessible but resource-blocked (two simultaneous distinctions, cap one).
    r=analyze(span([1,2]),[((1,2),(1,2))],[( ((),(1,2)), )],[(1,1),(2,1)],2)
    assert all(x['resource_blocked']==1 for x in r.values())
    # Common guarantee never withdrawn: no repair needed.
    c=[((1,),(3,))];r=analyze(span([2]),c,[c],[],0)
    assert all(x['zero_cost']==1 for x in r.values())

def stream(seed):
    rng=Random(seed)
    for i in range(CASES):
        A=Z
        while dim(A)<3+(i%2):A=span((*A,rng.randrange(1,32)))
        sides=[(1,2, *rng.sample(range(1,32),rng.randrange(2))) for _ in range(2)]
        initial=[(s,(rng.choice(sorted(span((*A,*s))-{0})),)) for s in sides]
        scenarios=[[(tuple(r for j,r in enumerate(s) if j not in deleted),t) for s,t in initial] for deleted in ({0},{1},{0,1})]
        lib=[(rng.randrange(1,32),rng.randint(1,3)) for _ in range(5)]
        yield A,initial,scenarios,lib,2+i%2

if __name__=='__main__':
    controls();out=[]
    for seed in SEEDS:
        totals={m:Counter() for m in ('present','anticipatory','extra_allowed')};comparisons=Counter()
        for args in stream(seed):
            r=analyze(*args)
            for m,v in r.items():totals[m].update(v)
            for m,b in [('anticipatory','present'),('extra_allowed','anticipatory')]:
                a,c=r[m],r[b]
                comparisons[m+'_fewer_blocked']+=a['blocked']<c['blocked']
                comparisons[m+'_same_blocked_lower_cost']+=a['blocked']==c['blocked'] and a['cost']<c['cost']
        out.append(dict(seed=seed,cases=CASES,totals=totals,comparisons=comparisons))
    print(json.dumps(dict(controls=5,scenarios_per_case=3,streams=out),indent=2))
