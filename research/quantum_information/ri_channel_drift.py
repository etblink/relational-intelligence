"""Exact bounded-drift gain certificates, provisional RI L1."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
import json

ZERO, ONE = F(0), F(1)

def project(refs, rate, t):
    # refs = (time, observed gain, absolute measurement error).
    intervals = [(s, max(ZERO,z-e), min(ONE,z+e)) for s,z,e in refs]
    if any(a>b for s,a,b in intervals): return None
    if any(a>d+rate*abs(s-u) for s,a,b in intervals for u,c,d in intervals): return None
    return (max([ZERO]+[a-rate*abs(t-s) for s,a,b in intervals]),
            min([ONE]+[b+rate*abs(t-s) for s,a,b in intervals]))

def target(gain,y,eps):
    if gain is None: return None
    a,b=gain;l,u=max(-ONE,y-eps),min(ONE,y+eps)
    if l>u or l>b or u< -b: return None
    if a==0 and l<=0<=u:return -ONE,ONE
    lo=max(-ONE,l/b) if l>=0 else (max(-ONE,l/a) if a else -ONE)
    hi=min(ONE,u/b) if u<=0 else (min(ONE,u/a) if a else ONE)
    return lo,hi

def controls():
    # Contradictory history: last reference alone appears valid.
    assert project([(0,ZERO,ZERO),(2,ONE,ZERO)],F(1,4),3) is None
    assert project([(2,ONE,ZERO)],F(1,4),3)==(F(3,4),ONE)
    # No drift restriction across an unobserved gap: even exact past references do not fix current gain.
    assert target((ZERO,ONE),ZERO,ZERO)==(-ONE,ONE)
    # For same zero observation, gain can vanish or input can vanish.
    assert F(1)*ZERO==ZERO*ONE
    # No drift and exact positive reference give a point certificate.
    assert target(project([(0,F(3,4),ZERO)],ZERO,3),F(3,8),ZERO)==(F(1,2),F(1,2))
    # Declared example: a new exact reference resolves a prior loss of precision.
    ref=[(0,F(3,4),F(1,16))];r=F(1,16);y=F(1,2);e=F(1,16)
    records=[]
    for t in range(9):
        g=project(ref,r,t);x=target(g,y,e)
        records.append(dict(t=t,gain=list(map(str,g)),coherence=list(map(str,x)),width=str(x[1]-x[0]),qualified=x[1]-x[0]<=F(1,2)))
    fresh=target(project(ref+[(5,F(3,4),ZERO)],r,5),y,e)
    return dict(aging=records,fresh_at_5=list(map(str,fresh)),fresh_width=str(fresh[1]-fresh[0]))

def main():
    example=controls();out=[]
    grid=[F(i,4) for i in range(5)]
    readings=[F(i,4) for i in range(-1,6)]
    ys=[F(i,4) for i in range(-5,6)]
    xs=[F(i,16) for i in range(-16,17)]
    for rate in (ZERO,F(1,4),F(1,2)):
        paths=[p for p in product(grid,repeat=4) if all(abs(p[i+1]-p[i])<=rate for i in range(3))]
        counts=Counter(paths=len(paths))
        for z0,z2,e in product(readings,readings,(ZERO,F(1,4))):
            refs=[(0,z0,e),(2,z2,e)]
            g=project(refs,rate,3);last=project(refs[1:],rate,3)
            possible={p[3] for p in paths if abs(p[0]-z0)<=e and abs(p[2]-z2)<=e}
            counts['histories']+=1
            assert (g is None)==(not possible)
            if g is None:
                counts['rejected']+=1
                counts['last_only_misses_rejection']+=last is not None
                continue
            assert g==(min(possible),max(possible))
            assert possible=={x for x in grid if g[0]<=x<=g[1]}
            assert last is not None and last[0]<=g[0]<=g[1]<=last[1]
            counts['strict_history_tightening']+=g!=last
            counts['gain_grid_checks']+=len(grid)
            for y,eps in product(ys,(ZERO,F(1,4))):
                full=target(g,y,eps);simple=target(last,y,eps)
                counts['target_cases']+=1
                if full is None:
                    counts['target_rejected']+=1
                else:
                    assert simple is not None and simple[0]<=full[0]<=full[1]<=simple[1]
                    counts['strict_target_tightening']+=full!=simple
                    counts['full_uncertainty']+=full==(-ONE,ONE)
                    counts['strict_sign']+=full[0]>0 or full[1]<0
                    counts['precision_half']+=full[1]-full[0]<=F(1,2)
                # independent multiplication-interval membership test for each target x.
                for x in xs:
                    lo,hi=sorted((g[0]*x,g[1]*x))
                    valid=max(lo,y-eps)<=min(hi,y+eps)
                    assert valid==(full is not None and full[0]<=x<=full[1])
                    counts['target_membership_checks']+=1
        out.append(dict(rate=str(rate),counts=dict(counts)))
    print(json.dumps(dict(controls=5,example=example,streams=out),indent=2))

if __name__=='__main__':main()
