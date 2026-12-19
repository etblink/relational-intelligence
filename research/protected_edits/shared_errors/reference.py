"""Reference using source corners, boundary candidates and explicit probe trees."""
from fractions import Fraction as F
from itertools import product
from functools import cache


@cache
def corners(world, radii):
    points = []
    for signs in product((-1, 1), repeat=1 + max(map(int, world))):
        points.append(tuple(r * signs[int(g)] for r, g in zip(radii, world)))
    return tuple(points)


def worst(w, world, radii):
    return max(abs(sum(x*y for x,y in zip(w,v))) for v in corners(world, radii))


@cache
def solve(rows, radii, worlds, tol):
    # Columns of the 2-by-k response map. Use a nonzero minor and cross product.
    if len(rows) == 1:
        if rows[0][0] == 0:
            raise ValueError("expected P")
        return None
    (a,b),(c,d) = rows[:2]
    determinant = a*d-b*c
    start = (-c/determinant, a/determinant)
    if len(rows) == 2:
        return start if all(worst(start,g,radii) <= tol for g in worlds) else None
    e,f = rows[2]
    start += (F(0),)
    slope = (c*f-d*e, e*b-f*a, determinant)
    dot = lambda x,y: sum(i*j for i,j in zip(x,y))
    candidates = {-dot(start,slope)/dot(slope,slope)}
    for g in worlds:
        for v in corners(g, radii):
            if dot(v,slope):
                candidates.add((tol-dot(v,start))/dot(v,slope))
    options = [tuple(x+t*y for x,y in zip(start,slope)) for t in candidates]
    return min((w for w in options if all(worst(w,g,radii) <= tol for g in worlds)),
               key=lambda w: dot(w,w), default=None)


@cache
def bounded(worlds, depth):
    if depth == 0:
        return {(worlds,)}
    out = {(worlds,)}
    for i,j in ((0,1),(0,2),(1,2)):
        same = tuple(g for g in worlds if g[i] == g[j])
        diff = tuple(g for g in worlds if g[i] != g[j])
        if same and diff:
            out.update(x+y for x,y in product(bounded(same,depth-1), bounded(diff,depth-1)))
    return out


def min_depth(worlds, accepted):
    for d in range(4):
        if any(all(group in accepted for group in leaves) for leaves in bounded(worlds,d)):
            return d
    raise AssertionError(worlds)
