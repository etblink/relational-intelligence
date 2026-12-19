"""Reference by plane intersections and affine boundary candidates."""
from fractions import Fraction as F
from itertools import combinations, product
from functools import cache


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def cross(a,b):
    x,y,z = a
    u,v,w = b
    return y*w-z*v,z*u-x*w,x*v-y*u


@cache
def triples(normals):
    out = []
    for i,j,k in combinations(range(len(normals)),3):
        a,b,c = (normals[t] for t in (i,j,k))
        det = dot(a,cross(b,c))
        if det:
            out.append(((i,j,k), tuple(zip(cross(b,c),cross(c,a),cross(a,b))),det))
    return out


@cache
def vertices(radii, s, h, blocks, scale=200):
    # Integer arithmetic in units of 1/200 for the frozen grid.
    normal, rhs = [], []
    def cut(n,d):
        if (scale*d).denominator != 1:
            raise ValueError("off-grid input")
        normal.append(n)
        rhs.append(int(scale*d))
    for i,r in enumerate(radii):
        for sign in (-1,1):
            cut(tuple(sign*int(k==i) for k in range(3)),r)
    for i,j in combinations(range(3),2):
        if blocks[i] == blocks[j]:
            for sign in (-1,1):
                cut(tuple(sign*(int(k==i)-int(k==j)) for k in range(3)),h+sign*(s[i]-s[j]))
    points = set()
    for inds,adj,det in triples(tuple(normal)):
        b = tuple(rhs[i] for i in inds)
        p = tuple(dot(row,b)//det for row in adj)
        if abs(det)!=1:
            raise AssertionError("nonunit minor")
        if all(dot(a,p)<=b for a,b in zip(normal,rhs)):
            points.add(p)
    return frozenset(tuple(F(z,scale) for z in p) for p in points)


def response(rows, errors, tolerance):
    # Represent the solution by a particular point and a cross-product direction.
    if len(rows)==1:
        return None
    (a,b),(c,d) = rows[:2]
    det = a*d-b*c
    start = (-c/det,a/det)
    if len(rows)==2:
        return start if max(abs(dot(start,e)) for e in errors)<=tolerance else None
    start += (F(0),)
    slope = cross(*zip(*rows))
    candidates = {-dot(start,slope)/dot(slope,slope)}
    constraints = [(dot(start,e),dot(slope,e)) for e in errors]
    for offset,rate in constraints:
        if rate:
            candidates.update((b-offset)/rate for b in (tolerance,-tolerance))
    valid = [tuple(a+t*b for a,b in zip(start,slope)) for t in candidates
             if all(abs(x+t*y)<=tolerance for x,y in constraints)]
    return min(valid,key=lambda w:dot(w,w),default=None)
