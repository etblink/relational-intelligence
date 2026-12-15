"""Retained teaching: finite horizon on the existing calibrated channels."""
import json
from functools import lru_cache
from itertools import product
from collections import Counter, defaultdict
from pathlib import Path
import importlib.util
source = Path(__file__).resolve().parents[1] / "relational_calibration" / "study.py"
spec = importlib.util.spec_from_file_location("ri_prior_calibration", source)
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)

CELLS = ((0,0),(0,3),(1,0),(1,3))
ROOT = (-1,)*4
ASSIGN = tuple(product(range(16),repeat=2))
REPS = tuple(next(x for x in old.TABLES if old.pair(x)==p) for p in range(4))
STATES = tuple(product((-1,0,1),repeat=4))

def bit(f,k):
    j,p=CELLS[k]
    return old.report(f[j],p)

def extend(s,k,v): return s[:k]+(v,)+s[k+1:]

def burden(k): return int(k<2)

@lru_cache(None)
def compatible(s):
    return tuple(f for f in ASSIGN if all(v==-1 or bit(f,k)==v for k,v in enumerate(s)))

@lru_cache(None)
def fresh(s,cap,b):
    S=tuple((*f,x) for f in compatible(s) for x in REPS)
    n,q,t=old.solve(S,(0,1),cap,b)
    h,q2,d,v=old.evaluate(S,t,cap,b)
    assert (n,q)==(v,q2)==old.reference(S,cap,b)
    return h,q,d,v,t

# Independent characterization: partial equal-case calibration must
# contradict the observed transcript at both possible equal inputs.
def certificate(s,js,rs):
    return all(any(s[2*j+i]!=-1 and s[2*j+i]!=r for j,r in zip(js,rs)) for i in (0,1))

def check_certificate():
    count=0
    for s in STATES:
        S=tuple((*f,x) for f in compatible(s) for x in REPS)
        for js in ((),(0,),(1,),(0,1)):
            for rs in product((0,1),repeat=len(js)):
                T=tuple(w for w in S if all(old.response(w,j)==r for j,r in zip(js,rs)))
                if T:
                    assert old.certified(T)==certificate(s,js,rs)
                    count+=1
    return count

# score = lifetime total net in 4x assignment units, minus burden,
# minus teaching queries. Burden and teaching count are assignment sums.
def planner(cap,tc,b,H):
    @lru_cache(None)
    def rec(s):
        n=len(compatible(s)); best=(H*fresh(s,cap,b)[3],0,0,-1)
        for k,v in enumerate(s):
            if v!=-1 or sum(s[i]!=-1 for i in (0,1))+burden(k)>tc: continue
            l,r=(rec(extend(s,k,v)) for v in (0,1))
            cand=(l[0]+r[0]-4*n,l[1]+r[1]-burden(k)*n,l[2]+r[2]-n,k)
            if cand[:3]>best[:3]: best=cand
        return best
    return rec

# Separate explicit assignment-set recurrence with leaf score computed
# directly using the earlier tree enumeration, not the teaching DP.
def reference(cap,tc,b,H):
    @lru_cache(None)
    def visit(fs,unread,left):
        S=tuple((*f,x) for f in fs for x in REPS)
        net,_=old.reference(S,cap,b)
        opts=[(H*net,0,0)]
        for k in unread:
            if burden(k)>left: continue
            rem=tuple(j for j in unread if j!=k)
            arms=[tuple(f for f in fs if bit(f,k)==v) for v in (0,1)]
            L,R=(visit(a,rem,left-burden(k)) for a in arms)
            opts.append((L[0]+R[0]-4*len(fs),L[1]+R[1]-burden(k)*len(fs),L[2]+R[2]-len(fs)))
        return max(opts)
    out=visit(ASSIGN,tuple(range(4)),tc)
    visit.cache_clear()
    return out

def replay(choose,cap,tc,b,H):
    totals=Counter(); counts=Counter()
    for f in ASSIGN:
        s=ROOT; q=d=0
        while (k:=choose(s))!=-1:
            assert s[k]==-1
            q+=1; d+=burden(k); assert d<=tc
            s=extend(s,k,bit(f,k))
        totals.update(teach=q,teach_burden=d)
        counts[str(q)]+=1
        _,_,_,_,t=fresh(s,cap,b)
        for x in REPS:
            w=(*f,x); js=[]; rs=[]; node=t
            while node[0]!=-1:
                j=node[0]; assert j not in js
                r=old.response(w,j); js.append(j); rs.append(r); node=node[1+r]
            h=certificate(s,js,rs)
            assert not h or old.unequal(old.pair(x))
            external=sum(old.cost(j) for j in js); assert external<=cap
            totals.update(hits=int(h),fresh_queries=len(js),fresh_burden=external)
    net=H*(b*totals['hits']-totals['fresh_queries'])-4*totals['teach']
    return dict(totals,net=net,teaching_histogram=dict(sorted(counts.items())))

def score(r): return r['net'],-r['teach_burden'],-r['teach']

def fixed(sub): return lambda s: next((k for k in sub if s[k]==-1),-1)

def main():
    cert_checks=check_certificate()
    for s,cap,b in product(STATES,(0,1),(4,8)):
        fresh(s,cap,b)
    # Exact fresh results from original prior census, scaled by 16.
    full_controls=[]
    for cap,b in product((0,1),(4,8)):
        for subset in ((),(0,1,2,3)):
            r=replay(fixed(subset),cap,2,b,1)
            groups=defaultdict(list)
            for w in old.WORLDS:
                groups[tuple(bit(w,k) for k in subset)].append(w)
            sums=[0]*4
            for L in groups.values():
                S=tuple(L); _,_,t=old.solve(S,(0,1),cap,b)
                sums=[a+c for a,c in zip(sums,old.evaluate(S,t,cap,b))]
            assert tuple(sums[:3])==tuple(16*r[k] for k in ('hits','fresh_queries','fresh_burden'))
            full_controls.append(sums)
    rows=[]
    for cap,tc in ((0,0),(1,0),(1,2)):
        for b,H in product((4,8),(1,2,4,8,16)):
            rec=planner(cap,tc,b,H)
            r=replay(lambda s:rec(s)[3],cap,tc,b,H)
            assert score(r)==rec(ROOT)[:3]==reference(cap,tc,b,H)
            choices=[]
            for flags in product((0,1),repeat=4):
                sub=tuple(k for k in range(4) if flags[k])
                if sum(burden(k) for k in sub)<=tc:
                    z=replay(fixed(sub),cap,tc,b,H)
                    choices.append((score(z),sub,z))
            _,sub,best=max(choices,key=lambda x:x[0])
            assert score(r)>=score(best) and best['net']>=0
            full=replay(fixed((0,1,2,3)),cap,tc,b,H) if tc==2 else None
            rows.append(dict(fresh_cap=cap,teaching_cap=tc,reward=b,horizon=H,adaptive=r,first=rec(ROOT)[3],fixed_subset=list(sub),best_fixed=best,full=full))
            rec.cache_clear()
    return dict(certificate_checks=cert_checks,fresh_checks=fresh.cache_info().currsize,full_controls=full_controls,teaching_checks=len(rows),rows=rows)

if __name__=='__main__': print(json.dumps(main(),separators=(',',':')))
