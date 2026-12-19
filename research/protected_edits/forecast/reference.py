"""Scalar generator and boundary enumeration, separate from forecast.py."""
from fractions import Fraction as F
from itertools import product


def sequence(b, a, v, c, s):
    wave = [a, a*c-v*s]
    for _ in range(4):
        wave.append(2*c*wave[-1]-wave[-2])
    return tuple(b+x for x in wave)


def bounds(readings, error, history):
    # Search cosine breakpoints in [-1,1] without clipping intervals.
    a, b, d, f, g = map(F, readings)
    constraints = [(f-a, d-b), (g-b, f-d)] if history else []
    candidates = {F(-1), F(-1, 2), F(1)}
    for height, rate in constraints:
        for side, part in product((-1, 1), repeat=2):
            den = rate + 2*error*side*part
            if den:
                candidates.add(((height-2*error*side)/den-1)/2)
    lower, upper = [], []
    for c in candidates:
        if abs(c) > 1:
            continue
        t = 2*c+1
        if any(abs(u-t*v) > error*(2+2*abs(t)) for u, v in constraints):
            continue
        if history and not error and abs(c) == 1:
            if c == 1 and not a == b == d == f == g:
                continue
            if c == -1 and not (a == d == g and b == f):
                continue
        # Optimize each measured coordinate separately.
        terms = [minmax(x, w, error) for x, w in [(d, 1), (f, -t), (g, t)]]
        lower.append(sum(pair[0] for pair in terms))
        upper.append(sum(pair[1] for pair in terms))
    if not lower or min(lower) > 100 or max(upper) < -100:
        return None
    return max(-100, min(lower)), min(100, max(upper))


def minmax(x, w, e):
    return sorted((w*(x-e), w*(x+e)))
