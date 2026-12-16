"""Finite common-side-information quotient: exact synthetic L1 study."""
from itertools import combinations
from random import Random
from collections import Counter
from time import perf_counter
import json

N=5; Z=frozenset([0]); SEEDS=(20270103,20270104); CASES=40

def span(rows):
    s=Z
    for r in rows:
        if r not in s:s=s|frozenset(x^r for x in s)
    return s

def dim(s):return len(s).bit_length()-1

def basis(s):
    out=[];w=Z
    for r in sorted(s):
        if r not in w:out.append(r);w=span(out)
    return out

def spaces(n):
    seen={Z};todo=[Z]
    for s in todo:
        for r in range(1,1<<n):
            if r not in s:
                t=span((*s,r))
                if t not in seen:seen.add(t);todo.append(t)
    return sorted(seen,key=lambda s:(dim(s),tuple(sorted(s))))

SP={n:spaces(n) for n in range(N+1)}
assert [len(SP[n]) for n in range(N+1)]==[1,2,5,16,67,374]

def cover(w,c):
    s,t=c;return set(t)<=span((*w,*s))

def oracle(w,c):
    s,t=c
    return not any(all((r&x).bit_count()%2==0 for r in (*w,*s)) and any((r&x).bit_count()%2 for r in t) for x in range(1<<N))

def project(s,d):return frozenset(r>>d for r in s)

def dp(old,lib,B):
    states={old:(0,())};visits=trans=0
    for i,(r,c) in enumerate(lib):
        nxt=states.copy()
        for a,(cost,ids) in states.items():
            visits+=1
            if cost+c>B:continue
            trans+=1;b=span((*a,r));cand=(cost+c,(*ids,i))
            if b not in nxt or cand<nxt[b]:nxt[b]=cand
        states=nxt
    return states,visits,trans

def solve(old,hard,soft,lib,k,B,d,quotient):
    start=perf_counter()
    if quotient:
        a0=project(old,d);ls=[(r>>d,c) for r,c in lib]
        h=[(tuple(r>>d for r in s),tuple(r>>d for r in t)) for s,t in hard]
        f=[((tuple(r>>d for r in s),tuple(r>>d for r in t)),v) for (s,t),v in soft]
        universe=SP[N-d]
    else:a0=old;ls=lib;h=hard;f=soft;universe=SP[N]
    eligible=[w for w in universe if dim(w)<=k and all(cover(w,c) for c in h)]
    values={w:sum(v for c,v in f if cover(w,c)) for w in eligible}
    states,visits,trans=dp(a0,ls,B)
    opt=min(((-values[w],cost,dim(w),tuple(sorted(w)),ids,w) for a,(cost,ids) in states.items() for w in eligible if w<=a),key=lambda x:x[:5])
    val,cost,bits,_,ids,w=opt
    A=span((*old,*(lib[i][0] for i in ids)))
    if quotient:
        w=span(min(r for r in A if r>>d==v) for v in basis(w))
        assert dim(w)==bits
    elapsed=perf_counter()-start
    assert w<=A and dim(w)<=k and cost==sum(lib[i][1] for i in ids)<=B
    assert all(oracle(w,c) for c in hard)
    assert -val==sum(v for c,v in soft if oracle(w,c))
    return (sum(v for c,v in soft)+val,cost,bits),states,dict(scored=len(states),eligible=len(eligible),checks=len(states)*len(eligible),visits=visits,transitions=trans,seconds=elapsed)

def case(old,hard,soft,lib,k,B,d):
    common=span(1<<i for i in range(d))
    assert all(common<=span(c[0]) for c in hard+[c for c,v in soft])
    a,full,x=solve(old,hard,soft,lib,k,B,d,False)
    b,quot,y=solve(old,hard,soft,lib,k,B,d,True)
    assert a==b
    mapped={}
    for s,v in full.items():
        q=project(s,d)
        if q not in mapped or v<mapped[q]:mapped[q]=v
    assert mapped==quot
    # Separately enumerate all affordable subsets, including duplicates.
    ref={}
    for j in range(len(lib)+1):
        for ids in combinations(range(len(lib)),j):
            c=sum(lib[i][1] for i in ids)
            if c>B:continue
            A=span((*old,*(lib[i][0] for i in ids)));v=(c,ids)
            if A not in ref or v<ref[A]:ref[A]=v
    assert ref==full
    return a,x,y

def controls():
    # Common bit not in accessible space: lift projected code using actual rows.
    a=case(span([3]),[((1,),(2,))],[(((1,),(4,)),9)],[(5,1)],2,1,1)
    assert a[0]==(0,1,2)
    # No common information, and entire domain supplied at decoding.
    assert case(span([1]),[((),(1,))],[(((),(2,)),9)],[(2,1)],2,1,0)[0]==(0,1,2)
    assert case(Z,[(tuple(1<<i for i in range(N)),(1,))],[],[],0,0,N)[0]==(0,0,0)
    # Same current coverage, different future acquisition options.
    target=((),(1,));A=span([2]);B=span([4]);q=3
    assert not cover(A,target) and not cover(B,target)
    assert cover(span((*A,q)),target) and not cover(span((*B,q)),target)
    # Dropping the common-side contract can invalidate the projected equivalence.
    assert project(span([1]),1)==project(Z,1)
    assert cover(span([1]),target) and not cover(Z,target)

def stream(seed):
    rng=Random(seed)
    for i in range(CASES):
        d=(1 if i%2==0 else 2) if seed==SEEDS[0] else (i%3)
        common=tuple(1<<j for j in range(d))
        old=span(rng.sample(range(1,32),2));k=2+i%2;B=3+i%4
        def side():return common+tuple(rng.sample(range(1,32),rng.randrange(2)))
        hard=[]
        for _ in range(2):
            s=side();t=(rng.choice(sorted(span((*old,*s))-{0})),);hard.append((s,t))
        soft=[((side(),tuple(rng.sample(range(1,32),rng.randint(1,2)))),rng.randint(1,9)) for _ in range(5)]
        lib=[(rng.randrange(1,32),rng.randint(1,3)) for _ in range(6)]
        yield old,hard,soft,lib,k,B,d

if __name__=='__main__':
    controls();out=[]
    for seed in SEEDS:
        total=Counter();full=Counter();quot=Counter();strata={};strict=0
        for args in stream(seed):
            obj,x,y=case(*args);d=args[-1]
            total.update(dict(loss=obj[0],cost=obj[1],bits=obj[2]));full.update(x);quot.update(y)
            strict+=y['scored']<x['scored'];assert y['scored']<=x['scored']
            z=strata.setdefault(d,Counter());z.update(dict(cases=1,full_states=x['scored'],quot_states=y['scored'],full_checks=x['checks'],quot_checks=y['checks']))
        out.append(dict(seed=seed,cases=CASES,objective=total,full=full,quotient=quot,strict_state_reductions=strict,strata=strata))
    print(json.dumps(dict(controls=5,streams=out),indent=2))
