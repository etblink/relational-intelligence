"""Exact full-access-span quotient; compare with frozen subset enumeration."""
from ri_target_directed import Problem, span, dim, key, oracle, stream, SEEDS
from collections import Counter
from itertools import combinations
import json


def quotient(p):
    states={p.old:(0,())};visits=transitions=0;peak=1
    for i,(q,c) in enumerate(p.lib):
        nxt=states.copy()
        for a,(cost,ids) in states.items():
            visits+=1
            if cost+c>p.B:continue
            transitions+=1;b=span((*a,q));candidate=(cost+c,(*ids,i))
            if b not in nxt or candidate<nxt[b]:nxt[b]=candidate
        states=nxt;peak=max(peak,len(states))
    options=[]
    for a,(cost,ids) in states.items():
        w=min((w for w in p.eligible if w<=a),key=lambda w:(-p.values[w],key(w)))
        options.append((p.values[w],cost,w,ids))
    v,c,w,ids=min(options,key=lambda o:(-o[0],o[1],key(o[2]),o[3]))
    assert c==p.cost(ids)<=p.B and dim(w)<=p.k and w<=p.avail(ids)
    assert all(oracle(w,ctx) for ctx in p.hard)
    assert v==sum(vv for ctx,vv in p.soft if oracle(w,ctx))
    # Independent enumerated subset map validates minimum cost for each reachable span.
    reference={}
    for j in range(len(p.lib)+1):
        for ids0 in combinations(range(len(p.lib)),j):
            c0=p.cost(ids0)
            if c0>p.B:continue
            a0=p.avail(ids0);candidate=(c0,ids0)
            if a0 not in reference or candidate<reference[a0]:reference[a0]=candidate
    # Exact cost, not necessarily lex tie of redundant sets (positive costs imply no cheapest redundant extension).
    assert states==reference
    return dict(loss=p.total-v,cost=c,bits=dim(w),scores=len(states),checks=len(states)*len(p.eligible),dp_visits=visits,dp_transitions=transitions,peak_states=peak)


def controls():
    a=span([1]); hard=[((),(1,))]; soft=[(((),(6,)),9)]
    p=Problem(a,hard,soft,[(2,1),(4,1),(2,2),(4,3),(6,3)],2,4)
    q=quotient(p); e=p.policy('exact');assert q['loss']==e['loss']==0 and q['cost']==e['cost']==2 and q['scores']<e['scores']
    p=Problem(a,hard,soft,[(2,1),(4,1)],2,1);assert quotient(p)['loss']==9
    p=Problem(a,hard,soft,[(2,1),(4,1)],1,2);assert quotient(p)['loss']==9
    p=Problem(a,hard,soft,[],2,0);assert quotient(p)['scores']==1


if __name__=='__main__':
    controls();out=[]
    for seed in SEEDS:
        totals={m:Counter() for m in ('exact','quotient')};strict=0
        for p in stream(seed):
            e=p.policy('exact');q=quotient(p)
            assert tuple(e[k] for k in ('loss','cost','bits'))==tuple(q[k] for k in ('loss','cost','bits'))
            assert q['scores']<=e['scores'];strict+=q['scores']<e['scores']
            totals['exact'].update(e);totals['quotient'].update(q)
        out.append(dict(seed=seed,cases=40,strict_reduction_cases=strict,totals=totals))
    print(json.dumps(dict(controls=4,streams=out),indent=2))
