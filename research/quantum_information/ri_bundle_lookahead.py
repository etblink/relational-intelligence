"""Exact finite GF(2) acquisition lookahead; synthetic L1 study."""
from itertools import combinations
from random import Random
from collections import Counter
from fractions import Fraction
import json

N=5; SIZE=1<<N; ZERO=frozenset([0]); SEEDS=(20261229,20261230); CASES=40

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

SP=spaces();assert len(SP)==374

def covers(w,c):
    s,t=c;return set(t)<=span(tuple(w)+tuple(s))

def oracle(w,c):
    s,t=c;rows=tuple(w)+tuple(s)
    return not any(all((r&x).bit_count()%2==0 for r in rows) and
                   any((r&x).bit_count()%2 for r in t) for x in range(SIZE))

class Problem:
    def __init__(self,old,hard,soft,lib,k,B):
        self.old,self.hard,self.soft,self.lib,self.k,self.B=old,hard,soft,lib,k,B
        self.total=sum(v for _,v in soft)
        self.eligible=[w for w in SP if dim(w)<=k and all(covers(w,c) for c in hard)]
        self.values={w:sum(v for c,v in soft if covers(w,c)) for w in self.eligible}
        assert old in self.eligible
    def cost(self,ids):return sum(self.lib[i][1] for i in ids)
    def avail(self,ids):return span(tuple(self.old)+tuple(self.lib[i][0] for i in ids))
    def policy(self,depth):
        memo={};checks=0
        def score(ids):
            nonlocal checks
            if ids not in memo:
                avail=self.avail(ids)
                checks+=len(self.eligible)
                w=min((w for w in self.eligible if w<=avail),key=lambda w:(-self.values[w],key(w)))
                memo[ids]=(self.values[w],self.cost(ids),w,ids)
            return memo[ids]
        def order(o):return (-o[0],o[1],key(o[2]),o[3])
        if depth is None:
            opts=(score(ids) for j in range(len(self.lib)+1) for ids in combinations(range(len(self.lib)),j) if self.cost(ids)<=self.B)
            o=min(opts,key=order)
        else:
            o=score(())
            while True:
                remaining=[i for i in range(len(self.lib)) if i not in o[3]]
                options=[]
                for j in range(1,min(depth,len(remaining))+1):
                    for bundle in combinations(remaining,j):
                        ids=tuple(sorted(o[3]+bundle))
                        if self.cost(ids)>self.B:continue
                        q=score(ids)
                        if q[0]>o[0]:options.append(q)
                if not options:break
                o=min(options,key=lambda q:(-Fraction(q[0]-o[0],q[1]-o[1]),order(q)))
        v,cost,w,ids=o
        assert cost<=self.B and dim(w)<=self.k and w<=self.avail(ids)
        assert all(oracle(w,c) for c in self.hard)
        assert v==sum(v for c,v in self.soft if oracle(w,c))
        return dict(loss=self.total-v,cost=cost,bits=dim(w),evals=len(memo),checks=checks)

def control():
    # One hard bit a; parity of d independent unknowns is the soft target.
    # Only individual coordinate acquisitions allowed.
    for d in (2,3,4):
        p=Problem(span([1]),[((),(1,))],[(((),(sum(1<<i for i in range(1,d+1)),)),9)],[(1<<i,1) for i in range(1,d+1)],2,d)
        assert p.policy(None)['loss']==0
        for h in (1,2,3):assert p.policy(h)['loss']==(0 if h>=d else 9)
    # Counterexample to dominance of larger positive-ratio lookahead, searched separately if encountered.
    # Cost blocking: even exhaustive search must leave target unresolved.
    p=Problem(span([1]),[((),(1,))],[(((),(6,)),9)],[(2,1),(4,1)],2,1)
    assert all(p.policy(h)['loss']==9 for h in (1,2,3,None))

def stream(seed):
    rng=Random(seed)
    for case in range(CASES):
        old=span(rng.sample(range(1,SIZE),2));k=2+case%2;B=3+case%4
        hard=[]
        for _ in range(2):
            s=tuple(rng.sample(range(1,SIZE),1)); t=(rng.choice(sorted(span(tuple(old)+s)-{0})),);hard.append((s,t))
        soft=[((tuple(rng.sample(range(1,SIZE),rng.randrange(3))),tuple(rng.sample(range(1,SIZE),rng.randint(1,2)))),rng.randint(1,9)) for _ in range(5)]
        lib=[(r,rng.randint(1,3)) for r in rng.sample(range(1,SIZE),6)]
        yield Problem(old,hard,soft,lib,k,B)

def main():
    control();out=[]
    for seed in SEEDS:
        totals={k:Counter() for k in ('greedy','pair','triple','exact')};comparisons=Counter();eligible=0;cases=[]
        for p in stream(seed):
            eligible+=len(p.eligible)
            r={k:p.policy(h) for k,h in [('greedy',1),('pair',2),('triple',3),('exact',None)]}
            for k,v in r.items():totals[k].update(v)
            for k in ('greedy','pair','triple'):
                assert r['exact']['loss']<=r[k]['loss']
                comparisons[k+'_matches_exact']+=r[k]['loss']==r['exact']['loss']
            for a,b in [('pair','greedy'),('triple','pair')]:
                comparisons[a+'_beats_'+b]+=r[a]['loss']<r[b]['loss']
                comparisons[a+'_loses_to_'+b]+=r[a]['loss']>r[b]['loss']
            cases.append(r)
        # Post-hoc scalar sensitivity, not reoptimization: loss+cost+lambda*distinct subset evaluations.
        sens={str(l):{k:float(sum(Fraction(r[k]['loss']+r[k]['cost'])+l*r[k]['evals'] for r in cases)) for k in totals} for l in (Fraction(0),Fraction(1,100),Fraction(1,10),Fraction(1))}
        out.append(dict(seed=seed,cases=CASES,total_optional=5*CASES,eligible_code_counts=eligible,totals={k:dict(v) for k,v in totals.items()},comparisons=dict(comparisons),sensitivity=sens))
    print(json.dumps(dict(controls=4,subspaces=len(SP),streams=out),indent=2))
if __name__=='__main__':main()
