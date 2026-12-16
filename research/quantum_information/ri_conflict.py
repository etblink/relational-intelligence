"""Source-group counterfactual consistency repair, RI L1."""
from itertools import combinations
from random import Random
from collections import Counter
from fractions import Fraction as F
from ri_cycle_audit import closure,bounds,cycle_oracle,EDGES
import json

M=4; ALL=(1<<M)-1

def subset(a,b):return a&b==a

def kept(rows,mask):return [e for s,e in rows if mask>>s&1]

def analyze(rows,costs,bad,target=(0,1)):
    ds={m:closure(kept(rows,m)) for m in range(ALL+1)}
    ok={m for m,d in ds.items() if d is not None}
    for m in ds:assert (m in ok)==cycle_oracle(kept(rows,m))
    conflicts=[m for m in ds if m not in ok and all((m^(1<<i)) in ok for i in range(M) if m>>i&1)]
    repairs=[m for m in ds if ALL^m in ok]
    for m in ds:assert (m in repairs)==all(m&c for c in conflicts)
    minimal=[m for m in repairs if not any(r!=m and subset(r,m) for r in repairs)]
    cost=lambda m:sum(costs[i] for i in range(M) if m>>i&1)
    opt=[m for m in repairs if cost(m)==min(map(cost,repairs))]
    assert all(m in minimal for m in opt)
    assert ALL^(1<<bad) in ok
    i,j=target
    intervals=[bounds(ds[ALL^m],i,j) for m in opt]
    def contains(r,x):return (r[0] is None or r[0]<=x) and (r[1] is None or x<=r[1])
    checks=0;holes=0
    # Test exact union membership against independently enumerated directed cycles
    # after adding an equality at each half-integer target value.
    for k in range(-12,13):
        x=F(k,2)
        actual=any(cycle_oracle(kept(rows,ALL^m)+[(i,j,x,x)]) for m in opt)
        expected=any(contains(r,x) for r in intervals)
        assert actual==expected;checks+=1
        lo=None if any(r[0] is None for r in intervals) else min(r[0] for r in intervals)
        hi=None if any(r[1] is None for r in intervals) else max(r[1] for r in intervals)
        holes+=contains((lo,hi),x) and not actual
    c=Counter(cases=1,mask_checks=len(ds),hitting_checks=len(ds),conflicts=len(conflicts),minimal_repairs=len(minimal),optimal_repairs=len(opt),target_checks=checks,minimum_cost=cost(opt[0]),multiple_optima=len(opt)>1,known_bad_omitted_some=any(not m&(1<<bad) for m in opt),known_bad_omitted_all=all(not m&(1<<bad) for m in opt),necessary_removal=bool(__import__('functools').reduce(int.__and__,opt)),target_unbounded=any(None in r for r in intervals),target_point=all(r==intervals[0] for r in intervals) and intervals[0][0] is not None and intervals[0][0]==intervals[0][1],union_hole_checks=holes,union_hole_cases=holes>0)
    return c

def controls():
    rows=[(0,(0,1,0,0)),(1,(0,1,2,2))]
    r=analyze(rows,[1,1,1,1],1);assert r['multiple_optima']==1 and r['union_hole_cases']==1 and r['known_bad_omitted_some']==1 and not r['necessary_removal']
    r=analyze(rows,[1,2,1,1],1);assert r['known_bad_omitted_all']==1 and r['target_point']==1
    rows += [(2,(0,1,0,0))]
    r=analyze(rows,[1,1,1,1],1);assert r['optimal_repairs']==1 and r['necessary_removal']==1 and not r['known_bad_omitted_some']
    r=analyze([(1,(0,1,0,0)),(1,(0,1,1,1))],[1]*4,1);assert r['target_unbounded']==1 and r['necessary_removal']==1
    r=analyze([], [1]*4,1);assert r['conflicts']==0 and r['minimum_cost']==0 and r['target_unbounded']==1

def main():
    controls();streams=[]
    for seed in (20270117,20270118):
        rng=Random(seed);counts=Counter()
        for k in range(20):
            p=[rng.randint(-1,1) for _ in range(4)];bad=1
            d=p[1]-p[0]
            rows=[(0,(0,1,d,d)),(1,(0,1,d+1,d+1))]
            for i,j in EDGES:
                s=rng.randrange(M);v=p[j]-p[i]+(1 if s==bad else 0);e=rng.randrange(2)
                rows.append((s,(i,j,v-e,v+e)))
            costs=[rng.randint(1,3) for _ in range(M)]
            counts.update(analyze(rows,costs,bad))
        streams.append(dict(seed=seed,counts=dict(counts)))
    print(json.dumps(dict(controls=5,streams=streams),indent=2))
if __name__=='__main__':main()
