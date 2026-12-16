"""Exact unknown-gain relational invariants on the logical Bloch ball."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
import json

Z=F(0); O=F(1)
GAINS=(Z,F(1,4),F(1,2),F(3,4),O)

def square(v):return sum(x*x for x in v)
def ray(v):
    # Oriented ray: preserve sign, unlike a projective line.
    scale=next((abs(x) for x in v if x),None)
    return None if scale is None else tuple(x/scale for x in v)

def obs(v,c):return (c*v[0],c*v[1],v[2])

def inv(v):return (v[2],ray(v[:2]))

def state_grid():
    g=[F(i,4) for i in range(-4,5)]
    states={v for v in product(g,repeat=3) if square(v)<=1}
    # Exact rational unit sphere, including non-axis states.
    p=[F(i,2) for i in range(-3,4)]
    for a,b in product(p,repeat=2):
        d=1+a*a+b*b
        v=(2*a/d,2*b/d,(1-a*a-b*b)/d)
        assert square(v)==1
        states.add(v);states.add(tuple(-x for x in v))
        states.add(tuple(x/2 for x in v))
    return sorted(states)

def possible(v,w,a,b):
    """Exact continuum-gain feasibility for a fixed rational candidate v."""
    if v[2]!=w[2]:return False
    if not any(v[:2]):return not any(w[:2])
    j=0 if v[0] else 1
    c=w[j]/v[j]
    return a<=c<=b and obs(v,c)==w

def formula(v,w,a,b):
    """Independent ray/radius characterization, squared radii avoid radicals."""
    if v[2]!=w[2]:return False
    q=square(w[:2]);r=square(v[:2])
    if not q:return a==0 or r==0
    return ray(v[:2])==ray(w[:2]) and a*a*r<=q<=b*b*r

def analyze(states,a,b):
    gains=[c for c in GAINS if a<=c<=b]
    fibers=defaultdict(set)
    for v,c in product(states,gains):fibers[obs(v,c)].add(v)
    # Continuum gain, discrete candidate states. A discrete gain fiber is
    # always a subset of the continuum candidate fiber.
    by_z=defaultdict(list)
    for v in states:by_z[v[2]].append(v)
    counts=dict(states=len(states),sample_pairs=len(states)*len(gains),outputs=len(fibers),candidate_checks=0,
                singleton=0,ray_unique=0,linear_xy_ambiguous=0,zero_output=0,zero_ambiguous=0)
    for w,known in fibers.items():
        candidates=set()
        for v in by_z[w[2]]:
            f=possible(v,w,a,b);assert f==formula(v,w,a,b)
            counts['candidate_checks']+=1
            if f:candidates.add(v)
        assert known<=candidates
        distinct={inv(v) for v in candidates}
        counts['singleton']+=len(candidates)==1
        counts['ray_unique']+=len(distinct)==1
        counts['linear_xy_ambiguous']+=len({v[:2] for v in candidates})>1
        if any(w[:2]):
            assert len(distinct)==1 and distinct=={inv(w)}
        else:
            counts['zero_output']+=1
            counts['zero_ambiguous']+=len(distinct)>1
            if a>0:assert distinct=={inv(w)}
    return counts

def controls():
    # Same complete output, different input X, all gains positive.
    assert obs((O,Z,Z),F(1,2))==obs((F(1,2),Z,Z),O)
    # Zero gain hides even the direction of a pure equatorial state.
    assert obs((O,Z,Z),Z)==obs((Z,O,Z),Z)
    # Positive known sign is essential; opposite signs and hidden rotations.
    assert obs((O,Z,Z),F(1,2))==obs((-O,Z,Z),F(-1,2))
    rotate=lambda v:(-v[1],v[0],v[2])
    assert rotate((O,Z,Z))==(Z,O,Z)
    # Pure input: equal output at positive gains implies same state by radius.
    p=(F(3,5),F(4,5),Z);assert square(p)==1
    assert obs(p,F(1,2))==(F(3,10),F(2,5),Z)
    # No transverse readout: longitudinal information cannot distinguish phases.
    assert (O,Z,Z)[2]==(Z,O,Z)[2]
    # Error cone: dot/cross identity; positive direction guaranteed for ||w||>eps.
    # Squared inequality cross(u,w)^2 <= eps^2 ||u||^2.
    tests=0
    for w in product([F(i,4) for i in range(-4,5)],repeat=2):
        for e in product([F(i,8) for i in range(-2,3)],repeat=2):
            eps=F(1,4)
            if square(e)>eps*eps or square(w)<=eps*eps:continue
            u=tuple(x-y for x,y in zip(w,e))
            dot=sum(x*y for x,y in zip(u,w));cross=u[0]*w[1]-u[1]*w[0]
            assert dot>0 and cross*cross<=eps*eps*square(u)
            tests+=1
    return tests

def main():
    errors=controls();states=state_grid();pure=[v for v in states if square(v)==1]
    rows=[]
    for label,ss in [('mixed_allowed',states),('pure_only',pure)]:
        for a,b in [(F(1,4),O),(Z,O),(F(1,2),F(1,2))]:
            r=analyze(ss,a,b)
            if a>0:assert r['ray_unique']==r['outputs']
            if a>0 and label=='pure_only':assert r['singleton']==r['outputs']
            if a==b and a>0:assert r['singleton']==r['outputs']
            rows.append(dict(domain=label,gain=[str(a),str(b)],**r))
    print(json.dumps(dict(controls=7,error_cone_checks=errors,rows=rows),indent=2))

if __name__=='__main__':main()
