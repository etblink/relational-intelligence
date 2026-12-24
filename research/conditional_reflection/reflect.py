"""Exact tests for conditional reflection and sufficient evidence. Standard library."""
from collections import Counter
from itertools import combinations_with_replacement, product
from fractions import Fraction as F
import json

ATOMS = list(product((-2,-1,1,2),(-1,1),(-1,1)))


def buckets(a):
    s,t,u=a
    return (), (t,), (t,s*s+2), (t,s*s+2,u)


def score(law,level):
    d=Counter()
    for a in law:
        d[buckets(a)[level]]+=a[0]
    optimum=sum(map(abs,d.values()))
    # Every binary weight on occupied cells extends to the whole observation set.
    ix = [list(d).index(buckets(a)[level]) for a in law]
    direct=max(abs(sum(a[0]*h[j] for a,j in zip(law,ix)))
               for h in product((-1,1),repeat=len(d)))
    assert direct==optimum
    return optimum


def moments(law):
    return tuple(sum(row[i]*row[j] for row in [(1,)+a for a in law])
                 for i,j in combinations_with_replacement(range(4),2))


def finite():
    hist=Counter()
    examples={}
    same={}
    pairs={}
    for law in combinations_with_replacement(ATOMS,4):
        scores=tuple(score(law,i) for i in range(4))
        assert list(scores)==sorted(scores)
        assert (scores[-1]==0)==(Counter(law)==Counter((-s,t,u) for s,t,u in law))
        depth=sum(x==0 for x in scores)
        hist[depth]+=1
        examples.setdefault(depth,(law,scores))
        key=moments(law)
        if key in same:
            other,old=same[key]
            for i in range(1,4):
                if bool(old[i])!=bool(scores[i]):
                    pairs.setdefault(i,[other,old,law,scores])
        else:
            same[key]=(law,scores)
    assert sum(hist.values())==3876
    return dict(cancellation_levels=hist,examples=examples,matched_moment_collisions=pairs,
                distinct_moment_vectors=len(same))


def mv(c,v):
    return tuple(sum(a*b for a,b in zip(row,v)) for row in c)


def first(c,m):
    # w=e1, L=e2. Positive definite C. Test m,Cm,C^2m and Cz,C^2z,C^3z.
    z=(0,1,0)
    v=mv(c,z)
    for k in range(3):
        if m[0] or v[0]:
            return k
        m,v=mv(c,m),mv(c,v)
    return None


def tilted(c,m,s):
    # Solve (I+2s C) times two right hand sides m and Cz by rational elimination.
    a=[[F(i==j)+2*s*c[i][j] for j in range(3)]+[F(m[i]),F(c[i][1])] for i in range(3)]
    for i in range(3):
        a[i]=[x/a[i][i] for x in a[i]]
        for k in range(3):
            if k!=i:
                a[k]=[x-a[k][i]*b for x,b in zip(a[k],a[i])]
    return a[0][3],a[0][4]


def gaussian():
    hist=Counter()
    for a,b,d in product((-1,0,1),repeat=3):
        c=((3,a,b),(a,3,d),(b,d,3))
        for m in product((-1,0,1),repeat=3):
            k=first(c,m)
            # Each numerator has degree at most 2. Three points suffice.
            same=all(tilted(c,m,s)==(0,0) for s in (0,1,2))
            assert same==(k is None)
            fine=(m[0]==0 and a==b==0)
            assert not fine or same
            label='full' if fine else 'coarse_only' if same else 'failure_at_'+str(k)
            hist[label]+=1
    return hist


def returns():
    # Optional separate example. One accepted transfer gives B capability at time 1.
    # B can pass a service to C at time 2. C can enable a benefit to A at time 3.
    data=[]
    for accepts,shares,back,cost in product((0,1),(0,1),(0,1),(1,3)):
        choices=1+accepts  # retain the option to decline
        c_gain=accepts*shares
        gross=16*F(1,2)**3*c_gain*back
        net=gross-cost*accepts
        data.append([accepts,shares,back,cost,choices,c_gain,int(gross),int(net)])
    return data


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print(json.dumps(dict(finite=finite(),gaussian=gaussian(),returns=returns()),indent=1,sort_keys=True))
