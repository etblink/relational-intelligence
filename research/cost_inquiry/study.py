import json
from functools import lru_cache
from fractions import Fraction

ROOTS = [(0x46fe,0x0298,64,4,4,192,56,192),
         (0x02fe,0x0050,256,12,11,700,128,256),
         (0x02fe,0x0000,256,52,44,1280,0,0)]
WEIGHTS = (1,4,16,128)
CAPS = (0,1,2,8)
REWARDS = (4,8)

def member(x):
    r = len({(x >> i) & 15 for i in range(0,16,4)})
    c = len({(x >> i) & 0x1111 for i in range(4)})
    return min(r,c) <= 2 and max(r,c) <= 3

P = frozenset(x for x in range(65536) if member(x))
V = frozenset(x & 65534 for x in P)
assert len(P)==2536 and len(V)==2264

def burden(j): return int(j % 4 < 2)

def solver(m,a,w,b,cap,mode):
    baseP=tuple(x for x in P if x&m==a)
    baseV=tuple(x for x in V if x&m==a)
    @lru_cache(None)
    def solve(mask,value,left):
        n = 1 << (16-mask.bit_count())
        inside = sum(x & mask == value for x in baseP)
        visible = sum(x & mask == value for x in baseV)
        W = n+(w-1)*inside
        if not visible: return b*n,0,-1
        if 2*visible==n: return 0,0,-1
        greedy_key=(0,0)
        best = (0,0,-1) if mode!='complete' else None
        for j in range(1,16):
            bit=1<<j
            if mask&bit or burden(j)>left: continue
            nxt=mask|bit
            if mode=='greedy':
                hit=sum(not any(x&nxt==y for x in baseV) for y in (value,value|bit))*n//2
                if b*hit<=W: continue
            l=solve(nxt,value,left-burden(j)); r=solve(nxt,value|bit,left-burden(j))
            gain=l[0]+r[0]-W; cost=l[1]+r[1]+W
            if mode=='greedy':
                # Rank by immediate gain, not by continuation.
                key=(b*hit-W,-j)
                if best is None or key>greedy_key:
                    best=(gain,cost,j); greedy_key=key
            elif best is None or (gain,-cost)>(best[0],-best[1]):
                best=(gain,cost,j)
        return best
    return solve

def reference(tables,free,w,b,cap,mode):
    @lru_cache(None)
    def rec(S,unread,left):
        if not any((x&65534) in V for x in S): return b*len(S),0
        if all((x&65534) in V for x in S): return 0,0
        W=sum(w if x in P else 1 for x in S)
        opts=[] if mode=='complete' else [(0,0)]
        for j in unread:
            if burden(j)>left: continue
            rem=tuple(k for k in unread if k!=j)
            L=tuple(x for x in S if not x&(1<<j)); R=tuple(x for x in S if x&(1<<j))
            l=rec(L,rem,left-burden(j)); r=rec(R,rem,left-burden(j))
            opts.append((l[0]+r[0]-W,l[1]+r[1]+W))
        return max(opts,key=lambda t:(t[0],-t[1]))
    ans=rec(tables,free,cap)
    rec.cache_clear()
    return ans

def replay(solve,tables,m,a,cap,w,b):
    hit=cp=co=bp=bo=mx=0
    baseV=tuple(y for y in V if y&m==a)
    for x in tables:
        mask,value,left=m,a,cap
        q=d=0
        while True:
            j=solve(mask,value,left)[2]
            if j<0: break
            bit=1<<j
            assert j>0 and not mask&bit and burden(j)<=left
            mask|=bit; value|=x&bit; left-=burden(j); q+=1; d+=burden(j)
        refuted=not any(y&mask==value for y in baseV)
        assert not refuted or (x&65534) not in V
        hit+=refuted; mx=max(mx,d)
        if x in P: cp+=q; bp+=d
        else: co+=q; bo+=d
    net=b*hit-co-w*cp
    total=len(tables)+(w-1)*sum(x in P for x in tables)
    return dict(hits=hit,cost_outside=co,cost_P=cp,burden_outside=bo,burden_P=bp,max_burden=mx,net=net,expected_net=str(Fraction(net,total)),first=solve(m,a,cap)[2])

def main():
    out=[]; checks=0
    for m,a,n,p,v,cc,h4,c4 in ROOTS:
        tables=tuple(x for x in range(65536) if x&m==a)
        free=tuple(j for j in range(1,16) if not m&(1<<j))
        assert (len(tables),sum(x in P for x in tables),sum(x& m==a for x in V))==(n,p,v)
        complete=solver(m,a,1,0,8,'complete')
        assert complete(m,a,8)[1]==cc
        assert reference(tables,free,1,0,8,'complete')==complete(m,a,8)[:2]
        for b in REWARDS:
            for cap in CAPS:
                for w in WEIGHTS:
                    s=solver(m,a,w,b,cap,'optimal')
                    r=replay(s,tables,m,a,cap,w,b)
                    assert (r['net'],r['cost_outside']+w*r['cost_P'])==s(m,a,cap)[:2]
                    assert reference(tables,free,w,b,cap,'optimal')==s(m,a,cap)[:2]
                    assert r['max_burden']<=cap
                    g=solver(m,a,w,b,cap,'greedy')
                    z=replay(g,tables,m,a,cap,w,b)
                    assert z['net']<=r['net'] and z['max_burden']<=cap
                    assert z['net']==g(m,a,cap)[0]
                    if b==4 and cap==8 and w==1: assert (r['hits'],r['cost_outside']+r['cost_P'])==(h4,c4)
                    out.append(dict(root=f'{m:04x}/{a:04x}',reward=b,cap=cap,weight=w,optimal=r,greedy=z))
                    checks+=1
                    # Reevaluate the same policy, without adapting it to another prior.
                    if w in (1,128):
                        r['transfer']={str(w2):replay(s,tables,m,a,cap,w2,b) for w2 in WEIGHTS}
                        if w==128:
                            assert all(Fraction(t['expected_net'])>=Fraction(r['expected_net']) for t in r['transfer'].values())
                    s.cache_clear(); g.cache_clear()
        for b in REWARDS:
            for w in WEIGHTS:
                scores=[r['optimal']['net'] for r in out if r['root']==f'{m:04x}/{a:04x}' and r['reward']==b and r['weight']==w]
                assert scores==sorted(scores)
    return dict(checks=checks,rows=out)

if __name__=='__main__': print(json.dumps(main(),indent=2))
