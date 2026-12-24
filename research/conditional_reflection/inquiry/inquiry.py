"""Exact finite minimax inquiry; all prices and channels are stipulated."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
import json
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'monitoring'))
from monitor import catalog, signature

# (error radius, self cost, external call count)
MODES=((2,1,0),(1,2,0),(0,4,0),(0,1,1))
CAPS=(0,1,2)
FALLBACKS=(2,4,6,8,10)

def patterns():
    by,baseline,_=catalog()
    offsets=list(product(*[(-2,0,2) if i!=3 else (0,) for i in range(7)]))
    groups=defaultdict(list)
    for m in baseline:
        ds=tuple(sorted({d for o in offsets for d in by.get(tuple(a+b for a,b in zip(m,o)),{})}))
        groups[ds].append(m)
    return sorted(groups.items())

def solve(ds,tol):
    vals=list(map(signature,ds))
    good=sum(1<<i for i,d in enumerate(ds) if sum(map(abs,d))<=tol)
    live=(1<<len(ds))-1
    assert good
    if good==live:
        return dict(fixed=[0]*3,adaptive=[0]*3,exact_only=[0]*3,plans=[[] for _ in CAPS])
    opp=[(i,j) for i,j in combinations(range(len(ds)),2) if bool(good>>i&1)!=bool(good>>j&1)]
    full=(1<<len(opp))-1
    cover={}
    parts={}
    for q in range(6):
        for e in (0,1,2):
            cover[q,e]=sum(1<<k for k,(i,j) in enumerate(opp) if abs(vals[i][q]-vals[j][q])>2*e)
            buckets=defaultdict(int)
            for i,v in enumerate(vals):
                for r in range(v[q]-e,v[q]+e+1):
                    buckets[r]|=1<<i
            parts[q,e]=tuple(sorted(set(buckets.values())))
    best=[(9,()) for _ in CAPS]
    exact=[9 for _ in CAPS]
    for menu in product(range(-1,4),repeat=6):
        chosen=tuple((q,a) for q,a in enumerate(menu) if a>=0)
        c=sum(MODES[a][1] for q,a in chosen)
        b=sum(MODES[a][2] for q,a in chosen)
        if c>8 or b>2:
            continue
        covered=0
        for q,a in chosen:
            covered|=cover[q,MODES[a][0]]
        if covered!=full:
            continue
        for cap in CAPS[b:]:
            best[cap]=min(best[cap],(c,chosen))
            if all(a>=2 for q,a in chosen):
                exact[cap]=min(exact[cap],c)
    @lru_cache(None)
    def opt(s,b):
        if s&good in (0,s):
            return 0, None
        ans=(9,None)
        for q in range(6):
            for a,(e,c,k) in enumerate(MODES):
                if k>b:
                    continue
                nxt={s&v for v in parts[q,e]}-{0}
                if s in nxt:
                    continue
                score=c+max(opt(x,b-k)[0] for x in nxt)
                if score<ans[0]:
                    ans=(score,(q,a))
        assert ans[0]<=8
        return ans
    adapt=[opt(live,b)[0] for b in CAPS]
    fix=[x[0] for x in best]
    assert all(a<=f<=e<=8 for a,f,e in zip(adapt,fix,exact))
    out=dict(fixed=fix,adaptive=adapt,exact_only=exact,plans=[x[1] for x in best])
    # A constructive adaptive witness whenever it is strictly better.
    def tree(s,b):
        price,action=opt(s,b)
        if action is None:
            return dict(safe=bool(s&good),states=s.bit_count())
        q,a=action
        e,c,k=MODES[a]
        outcomes=defaultdict(list)
        for r in range(-12-e,13+e):
            nxt=sum(1<<i for i,v in enumerate(vals) if s>>i&1 and abs(v[q]-r)<=e)
            if nxt:
                outcomes[nxt].append(r)
        return dict(cost=price,query=q,mode=a,branches=[dict(reports=rs,then=tree(x,b-k)) for x,rs in sorted(outcomes.items())])
    out['adaptive_witnesses']={str(b):tree(live,b) for b in CAPS if adapt[b]<fix[b]}
    return out

def summarize(rows):
    stats={}
    for t in (0,2):
        rr=[(r['count'],r['targets'][str(t)]) for r in rows]
        stats[str(t)]=[]
        for b in CAPS:
            h={policy:Counter() for policy in ('fixed','adaptive','exact_only')}
            for n,r in rr:
                for policy in h:
                    h[policy][r[policy][b]]+=n
            stats[str(t)].append(dict(cap=b,histograms=h,
                fixed_gap=sum(n for n,r in rr if r['adaptive'][b]<r['fixed'][b]),
                precision_gap=sum(n for n,r in rr if r['fixed'][b]<r['exact_only'][b]),
                strict_regret_gain={str(f):sum(n for n,r in rr if 0<r['adaptive'][b]<f) for f in FALLBACKS}))
    return stats

def main():
    rows=[]
    for ds,ms in patterns():
        rows.append(dict(states=ds,signatures=ms,count=len(ms),targets={str(t):solve(ds,t) for t in (0,2)}))
    assert sum(r['count'] for r in rows)==572
    return dict(modes=MODES,rows=rows,summary=summarize(rows))

if __name__=='__main__':
    assert __debug__
    print(json.dumps(main(),indent=2,sort_keys=True))
