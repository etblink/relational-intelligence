"""Exact affine model-family audit, synthetic GF(2), finite nonadaptive probes."""
from itertools import combinations
from random import Random
from collections import Counter
import json

N=5; Z=frozenset([0]); ALL=range(1<<N)
SEEDS=(20270111,20270112); CASES=40


def span(rows):
    s=Z
    for r in rows:
        if r not in s:s=s|frozenset(x^r for x in s)
    return s


def dim(s):return len(s).bit_length()-1


def dot(a,b):return (a&b).bit_count()%2


def signature(rows,t):return tuple(dot(r,t) for r in rows)


def analyze(t0,K,lib,B):
    H={t0^k for k in K};orth={x for x in ALL if all(not dot(x,k) for k in K)}
    choices=[]
    for j in range(len(lib)+1):
        for ids in combinations(range(len(lib)),j):
            cost=sum(lib[i][1] for i in ids)
            if cost>B:continue
            S=span(lib[i][0] for i in ids);d=dim(S&orth);r=dim(S);f=r-d
            choices.append((ids,cost,S,d,r,f))
    # Same finite nonadaptive search for each exact optimizer. Cost before secondary rank.
    family=min(choices,key=lambda a:(-a[5],a[1],-a[3],a[0]))
    broad=min(choices,key=lambda a:(-a[4],a[1],-a[3],a[0]))
    audit=min(choices,key=lambda a:(-a[3],-a[4],a[1],a[0]))
    # Cheapest independent probes, no assumption about H.
    ids=[];S=Z;cost=0
    for i in sorted(range(len(lib)),key=lambda i:(lib[i][1],i)):
        q,c=lib[i]
        if q not in S and cost+c<=B:ids.append(i);S=span((*S,q));cost+=c
    cheap=next(a for a in choices if a[0]==tuple(sorted(ids)))
    results={}
    full=span(q for q,c in lib);full_d=dim(full&orth)
    for name,a in [('cheap',cheap),('family',family),('broad',broad),('audit',audit)]:
        ids,cost,S,d,r,f=a;rows=[lib[i][0] for i in ids]
        assert f==dim(span(sum(dot(x,k)<<j for j,x in enumerate(rows)) for k in K))
        predicted={signature(rows,h) for h in H}
        totals=Counter(cost=cost,rank=r,diagnostic_rank=d,family_rank=f)
        for t in ALL:
            obs=signature(rows,t);matches=[h for h in H if signature(rows,h)==obs]
            ambient=[h for h in ALL if signature(rows,h)==obs]
            reject=not matches
            assert reject==(obs not in predicted)==any(dot(x,t^t0) for x in S&orth)
            assert len(ambient)==2**(N-r)
            assert len(matches)==(0 if reject else len(K)//2**f)
            if t in H:
                assert not reject
                totals['inside']+=1
                totals['inside_unique']+=len(matches)==1
            else:
                totals['outside']+=1
                totals['detected']+=reject
                totals['false_unique']+=len(matches)==1
                totals['undetected_accessible']+=not reject and any(dot(x,t^t0) for x in full&orth)
            # Full-space honest inference only when all candidates agree on each probe target.
            for x in ALL:
                assert (len({dot(x,h) for h in ambient})==1)==(x in S)
        assert totals['detected']==2**N-2**(N-d)
        assert totals['undetected_accessible']==2**(N-d)-2**(N-full_d)
        totals['full_dictionary_detectable']=2**N-2**(N-full_d)
        results[name]=totals
    assert audit[3]>=max(a[3] for a in (cheap,family,broad))
    assert family[5]>=max(a[5] for a in (cheap,broad,audit))
    assert broad[4]>=max(a[4] for a in (cheap,family,audit))
    return results


def controls():
    # Neither probe by itself refutes H=span(a+b); together their XOR does.
    K=span([3]);t=1
    assert all(signature([q],t) in {signature([q],h) for h in K} for q in (1,2))
    assert signature([1,2],t) not in {signature([1,2],h) for h in K}
    a=analyze(0,K,[(1,1),(2,1)],2);assert a['audit']['diagnostic_rank']==1
    # Full library sees only a; outside states differing on b cannot be detected.
    a=analyze(0,span([1]),[(1,1)],1);assert a['audit']['detected']==0
    # A cheap identification probe vs a diagnostic probe at the same budget.
    a=analyze(0,span([1]),[(1,1),(2,1)],1);assert a['family']['family_rank']==1 and a['audit']['diagnostic_rank']==1
    # Empty library and nonzero affine offset.
    a=analyze(4,span([1]),[],0);assert all(v['detected']==0 for v in a.values())


def main():
    controls();out=[]
    for seed in SEEDS:
        rng=Random(seed);tot={m:Counter() for m in ('cheap','family','broad','audit')};cmp=Counter()
        for i in range(CASES):
            K=Z
            while dim(K)<2+i%2:K=span((*K,rng.randrange(1,32)))
            t0=rng.randrange(32);lib=[(q,rng.randint(1,3)) for q in rng.sample(range(1,32),7)];B=3+i%4
            r=analyze(t0,K,lib,B)
            for m,v in r.items():tot[m].update(v)
            for m in ('cheap','family','broad'):
                cmp['audit_more_detected_than_'+m]+=r['audit']['detected']>r[m]['detected']
                cmp['audit_lower_family_rank_than_'+m]+=r['audit']['family_rank']<r[m]['family_rank']
        out.append(dict(seed=seed,cases=CASES,totals=tot,comparisons=cmp))
    print(json.dumps(dict(controls=4,streams=out),indent=2))

if __name__=='__main__':main()
