"""Outer bound on the next true residual contrast, in thousandths."""
from fractions import Fraction as F


def clip(values, error, use_history=True):
    if len(values) != 5 or error < 0:
        raise ValueError('five measurements and a nonnegative error bound required')
    y = tuple(map(F, values))
    e = F(error)
    ends = []
    for sign, low, high in [(-1, F(-1), F(0)), (1, F(0), F(3))]:
        # Each sign gives ordinary half-lines in q.
        if use_history:
            for j in (0, 1):
                delta = y[j+3] - y[j]
                slope = y[j+2] - y[j+1]
                for side in (-1, 1):
                    # side*(delta - q*slope) <= 2*e*(1+sign*q)
                    m = -side*slope - 2*e*sign
                    r = 2*e - side*delta
                    if m > 0:
                        high = min(high, r/m)
                    elif m < 0:
                        low = max(low, r/m)
                    elif r < 0:
                        low, high = F(1), F(0)
        if low > high:
            continue
        # At the endpoint frequencies a physical rotation lacks the
        # repeated-root linear trend admitted by the recurrence.
        if use_history and not e and low == high:
            if low == 3 and len(set(y)) > 1:
                continue
            if low == -1 and y[2:] != y[:3]:
                continue
        for q in (low, high):
            prediction = y[2] + q*(y[4]-y[3])
            radius = e*(1+2*abs(q))
            ends.extend((prediction-radius, prediction+radius))
    if not ends or min(ends) > 100 or max(ends) < -100:
        return None
    return max(F(-100), min(ends)), min(F(100), max(ends))


def cheap(interval):
    return interval is not None and -10 <= interval[0] <= interval[1] <= 10
