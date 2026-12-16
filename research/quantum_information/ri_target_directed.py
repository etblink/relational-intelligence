"""L1 finite target-directed acquisition comparison, GF(2), standard library."""
from itertools import combinations
from random import Random
from fractions import Fraction
from collections import Counter
import json

N=5
Z=frozenset([0])
def span(rows):
    s=Z
    for r in rows:
        if r not in s: s=s|frozenset(x^r for x in s)
    return s

def dim(s): return len(s).bit_length()-1

def key(s): return dim(s),tuple(sorted(s))

def spaces():
    seen={Z}; todo=[Z]
    for s in todo:
        for x in range(1,1<<N):
            t=span((*s,x))
            if t not in seen: seen.add(t);todo.append(t)
    return sorted(seen,key=key)

SP=spaces();assert len(SP)==374

def cover(w,ctx):
    s,t=ctx;return set(t)<=span((*w,*s))

def oracle(w,ctx):
    s,t=ctx
    return not any(all((r&x).bit_count()%2==0 for r in (*w,*s)) and
                   any((r&x).bit_count()%2 for r in t) for x in range(1<<N))

class Problem:
    def __init__(self,old,hard,soft,lib,k,B):
        self.old,self.hard,self.soft,self.lib,self.k,self.B=old,hard,soft,lib,k,B
        self.total=sum(v for c,v in soft)
        self.eligible=[w for w in SP if dim(w)<=k and all(cover(w,c) for c in hard)]
        self.values={w:sum(v for c,v in soft if cover(w,c)) for w in self.eligible}
        assert old in self.eligible
    def cost(self,ids): return sum(self.lib[i][1] for i in ids)
    def avail(self,ids): return span((*self.old,*(self.lib[i][0] for i in ids)))
    def policy(self,mode):
        memo={}; dp=0; visits=0; peak=0
        def score(ids):
            if ids not in memo:
                a=self.avail(ids)
                w=min((w for w in self.eligible if w<=a),key=lambda w:(-self.values[w],key(w)))
                memo[ids]=(self.values[w],self.cost(ids),w,ids)
            return memo[ids]
        def order(o):return (-o[0],o[1],key(o[2]),o[3])
        def propose(ids,ctx):
            # Cheapest bundle giving access to target modulo old/acquired and side info.
            # DP merges equal reachable spans, not equal final encodings.
            nonlocal dp,visits,peak
            s,t=ctx;base=span((*self.avail(ids),*s));goal=set(t)
            if goal<=base:return ()
            states={base:(0,())};budget=self.B-self.cost(ids)
            for i,(q,c) in enumerate(self.lib):
                if i in ids:continue
                nxt=states.copy()
                for a,(cost,bundle) in states.items():
                    visits+=1
                    if cost+c>budget:continue
                    dp+=1;b=span((*a,q));cand=(cost+c,(*bundle,i))
                    if b not in nxt or cand<nxt[b]:nxt[b]=cand
                states=nxt;peak=max(peak,len(states))
            options=[v for a,v in states.items() if goal<=a]
            return min(options)[1] if options else ()
        if mode=='exact':
            o=min((score(ids) for j in range(len(self.lib)+1) for ids in combinations(range(len(self.lib)),j) if self.cost(ids)<=self.B),key=order)
        else:
            o=score(())
            while True:
                remaining=[i for i in range(len(self.lib)) if i not in o[3]]
                depth=2 if mode=='pair' else 1
                bundles={b for j in range(1,depth+1) for b in combinations(remaining,j)}
                if mode=='directed':
                    for ctx,_ in self.soft:
                        if not cover(o[2],ctx):
                            b=propose(o[3],ctx)
                            if b:bundles.add(b)
                opts=[]
                for b in sorted(bundles):
                    ids=tuple(sorted((*o[3],*b)))
                    if self.cost(ids)>self.B:continue
                    q=score(ids)
                    if q[0]>o[0]:opts.append(q)
                if not opts:break
                o=min(opts,key=lambda q:(-Fraction(q[0]-o[0],q[1]-o[1]),order(q)))
        v,c,w,ids=o
        assert c<=self.B and dim(w)<=self.k and w<=self.avail(ids)
        assert all(oracle(w,ctx) for ctx in self.hard)
        assert v==sum(vv for ctx,vv in self.soft if oracle(w,ctx))
        return dict(loss=self.total-v,cost=c,bits=dim(w),scores=len(memo),checks=len(memo)*len(self.eligible),dp_transitions=dp,dp_visits=visits,dp_peak=peak)

def controls():
    for d in (2,3,4):
        p=Problem(span([1]),[((),(1,))],[(((),(sum(1<<i for i in range(1,d+1)),)),9)],[(1<<i,1) for i in range(1,d+1)],2,d)
        assert p.policy('directed')['loss']==p.policy('exact')['loss']==0
        assert p.policy('pair')['loss']==(0 if d==2 else 9)
    # All observations insufficient, even ignoring budget.
    p=Problem(span([1]),[((),(1,))],[(((),(8,)),9)],[(2,1),(4,1)],2,2)
    assert all(p.policy(m)['loss']==9 for m in MODES)
    # Cheapest accessible target does not imply a feasible retained code.
    p=Problem(span([1]),[((),(1,))],[(((),(2,)),9)],[(2,1)],1,1)
    assert all(p.policy(m)['loss']==9 for m in MODES)

MODES=('greedy','pair','directed','exact')
SEEDS=(20270101,20270102)
CASES=40

def stream(seed):
    rng=Random(seed)
    for i in range(CASES):
        old=span(rng.sample(range(1,32),2));k=2+i%2;B=3+i%4
        hard=[]
        for _ in range(2):
            s=(rng.randrange(1,32),);t=(rng.choice(sorted(span((*old,*s))-{0})),);hard.append((s,t))
        lib=[(r,rng.randint(1,3)) for r in rng.sample(range(1,32),6)]
        soft=[]
        for j in range(5):
            s=tuple(rng.sample(range(1,32),rng.randrange(3)))
            if seed==SEEDS[1] and j<2:
                t=0
                for r,_ in rng.sample(lib,3+j):t^=r
                ts=(t,)
            else:ts=tuple(rng.sample(range(1,32),rng.randint(1,2)))
            soft.append(((s,ts),rng.randint(1,9)))
        yield Problem(old,hard,soft,lib,k,B)

if __name__=='__main__':
    controls();out=[]
    for seed in SEEDS:
        totals={m:Counter() for m in MODES};comparisons=Counter();prep=0
        for p in stream(seed):
            prep+=len(p.eligible)
            results={m:p.policy(m) for m in MODES}
            for m,r in results.items():
                assert r['loss']>=results['exact']['loss']
                totals[m].update(r);comparisons[m+'_matches_exact']+=r['loss']==results['exact']['loss']
            for b in ('greedy','pair'):
                comparisons['directed_beats_'+b]+=results['directed']['loss']<results[b]['loss']
                comparisons['directed_loses_'+b]+=results['directed']['loss']>results[b]['loss']
        out.append(dict(seed=seed,cases=CASES,eligible_codes=prep,totals=totals,comparisons=comparisons))
    print(json.dumps(dict(controls=5,subspaces=len(SP),streams=out),indent=2))
