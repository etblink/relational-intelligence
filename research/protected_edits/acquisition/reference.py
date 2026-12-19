"""Eliminate two variables using the pooled probe and first purchase."""
from fractions import Fraction as F
from itertools import product


def line(rows):
    # Rows are P=(1,1), optionally u=(a,b) and v=(c,d).
    if len(rows) == 1:
        return None
    (a, b) = rows[1]
    u = F(1) / (b-a)
    if len(rows) == 2:
        return (-a*u, u), (F(0), F(0))
    c, d = rows[2]
    slope = -(d-c)*u
    return (-a*u, u, F(0)), (-a*slope-c, slope, F(1))


def smallest_error(rows, radii):
    if len(rows) == 1:
        return None
    start, direction = line(rows)
    # Convex piecewise linear, with changes only where coefficients cross zero.
    events = {F(0)} | {-x/y for x, y in zip(start, direction) if y}
    return min(sum(r*abs(x+t*y) for r, x, y in zip(radii, start, direction))
               for t in events)


def solve(rows, radii, tol):
    if len(rows) == 1:
        return None
    start, direction = line(rows)
    lower = upper = None
    if tol is not None:
        for signs in product((-1, 1), repeat=len(rows)):
            weights = [r*s for r, s in zip(radii, signs)]
            room = tol - sum(w*x for w, x in zip(weights, start))
            slope = sum(w*y for w, y in zip(weights, direction))
            if slope > 0:
                upper = room/slope if upper is None else min(upper, room/slope)
            elif slope < 0:
                lower = room/slope if lower is None else max(lower, room/slope)
            elif room < 0:
                return None
    if lower is not None and upper is not None and lower > upper:
        return None
    curvature = sum(y*y for y in direction)
    t = -sum(x*y for x, y in zip(start, direction))/curvature if curvature else F(0)
    if lower is not None:
        t = max(lower, t)
    if upper is not None:
        t = min(upper, t)
    return tuple(x+t*y for x, y in zip(start, direction))
