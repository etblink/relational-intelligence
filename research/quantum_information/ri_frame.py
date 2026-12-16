"""Exact signed relative geometry and sparse access; synthetic RI L1."""
from fractions import Fraction as F
from itertools import product, combinations
from collections import defaultdict, Counter
import json

Z=(F(0),F(0)); V=[(F(a,4),F(b,4)) for a,b in product(range(-1,2),repeat=2)]
EDGES=list(combinations(range(3),2))
def norm(v):return sum(x*x for x in v)
def dot(v,w):return sum(x*y for x,y in zip(v,w))
def det(v,w):return v[0]*w[1]-v[1]*w[0]
def ratio(v,w):
    n=norm(v);return (dot(v,w)/n,det(v,w)/n)
def rotate(v,a,b,c):return (c*(a*v[0]-b*v[1]),c*(b*v[0]+a*v[1]))
def support(vs):return tuple(i for i,v in enumerate(vs) if v!=Z)
def canonical(vs):
    nz=support(vs)
    return tuple(ratio(vs[nz[0]],v) for v in vs) if nz else (Z,)*len(vs)
def signature(vs,edges,signed=True):
    nz=support(vs)
    # Both individual output norm ratios and edge relationships are available.
    scales=tuple(norm(v)/norm(vs[nz[0]]) for v in vs) if nz else (F(0),)*len(vs)
    return (nz,scales,tuple((i,j,ratio(vs[i],vs[j]) if signed else ratio(vs[i],vs[j])[0]) for i,j in edges if i in nz and j in nz))
def components(nz,edges):
    left=set(nz);out=[]
    while left:
        seen={min(left)}
        while True:
            grown=seen|{j for i,j in edges if i in seen and j in left}|{i for i,j in edges if j in seen and i in left}
            if grown==seen:break
            seen=grown
        left-=seen;out.append(seen)
    return out

def main():
    cases=list(product(V,repeat=3)); transforms=[(F(1),F(0),F(1,2)),(F(0),F(1),F(3,4)),(F(3,5),F(4,5),F(1,4))]
    transform_checks=0;graph_checks=0;controls=0;rows=[]
    # Canonical signature independently checked by explicit rotation/scale matrix.
    for vs in cases:
        for a,b,c in transforms:
            ws=tuple(rotate(v,a,b,c) for v in vs)
            assert canonical(vs)==canonical(ws)
            assert signature(vs,EDGES)==signature(ws,EDGES)
            transform_checks+=1
    for mask in range(8):
        edges=[e for i,e in enumerate(EDGES) if mask>>i&1]
        signed=defaultdict(set);unsigned=defaultdict(set);counts=Counter()
        for vs in cases:
            key=canonical(vs); sig=signature(vs,edges); s0=signature(vs,edges,False)
            signed[sig].add(key);unsigned[s0].add(key)
            nz=support(vs);comps=components(nz,edges)
            if len(comps)<=1:counts['connected_cases']+=1
            else:
                # Rotate one component alone through 90 degrees: valid grid state,
                # same observed signature and different global similarity orbit.
                ws=tuple(rotate(v,F(0),F(1),F(1)) if i in comps[-1] else v for i,v in enumerate(vs))
                assert signature(vs,edges)==signature(ws,edges) and canonical(vs)!=canonical(ws)
                counts['disconnected_witnesses']+=1
            graph_checks+=1
        for sig,keys in signed.items():
            nz=sig[0]
            assert (len(keys)==1)==(len(components(nz,edges))<=1)
        rows.append(dict(mask=mask,edges=len(edges),signed_signatures=len(signed),signed_ambiguous=sum(len(k)>1 for k in signed.values()),unsigned_signatures=len(unsigned),unsigned_ambiguous=sum(len(k)>1 for k in unsigned.values()),**counts))
    # Reflection has identical complete normalized Gram but reverses orientation.
    a=(F(1,4),F(0));b=(F(0),F(1,4));r=(a,b,Z);s=(a,(F(0),-F(1,4)),Z)
    assert signature(r,EDGES,False)==signature(s,EDGES,False) and signature(r,EDGES)!=signature(s,EDGES);controls+=1
    # Zero bridge is not an edge between nonzero vectors.
    r=(a,Z,b);s=(a,Z,a)
    assert signature(r,[(0,1),(1,2)])==signature(s,[(0,1),(1,2)]) and canonical(r)!=canonical(s);controls+=1
    # Different positive gains preserve relative angle but not relative magnitude.
    assert ratio(a,b)!=(ratio(a,(b[0]*2,b[1]*2))) and det(a,b)>0;controls+=1
    # Independent rotations destroy relative angles, even with unchanged norms.
    assert canonical((a,b,Z))!=canonical((a,a,Z));controls+=1
    # Zero gain makes all vectors vanish; distinct input structures collide.
    assert tuple(rotate(v,F(1),F(0),F(0)) for v in (a,b,Z))==(Z,Z,Z);controls+=1
    # Full unsigned Gram cannot distinguish a rank-two reflection; rank-one reflection can be a rotation.
    assert canonical((a,a,Z))==canonical(((-a[0],a[1]),(-a[0],a[1]),Z));controls+=1
    print(json.dumps(dict(cases=len(cases),transform_checks=transform_checks,graph_checks=graph_checks,controls=controls,rows=rows),indent=2))
if __name__=='__main__':main()
