"""Exact synthetic replay. Stdout is CSV and stderr is JSON."""
import csv
import json
import sys
from collections import Counter
from fractions import Fraction as F
from itertools import product

from forecast import cheap, clip
import reference

ANGLES = [(-4, 3), (-3, 4), (0, 5), (3, 4), (4, 3)]
VALUES = (-10, 0, 10)


def check(ok, detail):
    if not ok:
        raise AssertionError(detail)


def rotate(b, a, v, c, s):
    x, y = a, v
    out = []
    for _ in range(6):
        out.append(b+x)
        x, y = c*x-s*y, s*x+c*y
    return tuple(out)


def forecast(y, e):
    full, short = [clip(y, e, mode) for mode in (True, False)]
    check(full == reference.bounds(y, e, True), (y, e, 'full'))
    check(short == reference.bounds(y, e, False), (y, e, 'short'))
    h = max(abs(x-z) for x, z in zip(y, y[1:]))
    return full, short, (max(-100, y[-1]-h), min(100, y[-1]+h))


def stability():
    # Histories separated by 2 times (+1,-1,+1,-1,+1). Solve for
    # two distinct rational cosine waves using centered time j=-2..2.
    rows = []
    for n in (10, 100, 1000, 10000):
        c, d = 1-F(1, n), 1-F(2, n)
        # Difference of the two waves has values 2, -2, 2 at j=0,1,2.
        u = -4*(1+d)/((c-d)*(1-c))
        v = (u*(1-c)-4)/(1-d)
        def series(frequency, amplitude):
            return [amplitude*t for t in (2*frequency**2-1, frequency, 1,
                                          frequency, 2*frequency**2-1,
                                          4*frequency**3-3*frequency)]
        left = [x+2-u+v for x in series(c, u)]
        right = series(d, v)
        diff = [x-y for x,y in zip(left, right)]
        check(diff[:5] == [2,-2,2,-2,2], ('stability', diff))
        ratio = abs(diff[5])/2
        check(ratio == 8*(1+c)*(1+d)-1, ratio)
        rows.append(str(ratio))
    return rows


def controls():
    for y in [(0,0,0,0,1), (0,1,2,3,4), (0,1,-2,3,-4)]:
        check(forecast(y, 0)[0] is None, ('contradiction', y))
    for k in (-11, -10, 0, 10, 11):
        full = forecast([k]*5, 0)[0]
        check(full == (k,k) and cheap(full) == (abs(k)<=10), 'threshold')
    # Constant prefix followed by a discontinuity at use is unidentifiable.
    check(cheap(clip([0]*5,0)) and not cheap((20,20)), 'law break')
    for c, s in [(F(0), F(1)), (F(3,5), F(4,5))]:
        b = F(5)*(1-2*c)/(1-c)
        v = (b*(1-c)-10)/s
        y = rotate(b, -b, v, c, s)
        check(y[:4] == (0,10,10,0) and y[4] == -20*c, ('ambiguity', y))
        check(forecast(y[:5],0)[0] == (y[5], y[5]), 'fifth observation')
    for c in [F(-1), F(1), F(-99999,100000), F(99999,100000)]:
        y = reference.sequence(2, 3, 0, c, 0)
        check(forecast(y[:5],0)[0] == (y[5], y[5]), 'extreme frequency')


def main():
    controls()
    ratios = stability()
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow('path mask target low high short_low short_high past_low past_high'.split())
    totals = [Counter(), Counter()]
    paths = list(product(VALUES, VALUES, VALUES, ANGLES))
    for i, (b, a, v, (x, z)) in enumerate(paths):
        c, s = F(x,5), F(z,5)
        y = rotate(b, a, v, c, s)
        check(y == reference.sequence(b, a, v, c, s), ('generator', i))
        for mask in range(-1,32):
            e = int(mask >= 0)
            readings = tuple(u + (1 if mask & (1<<j) else -1)*e
                             for j,u in enumerate(y[:5]))
            full, short, past = forecast(readings, e)
            target = y[5]
            check(short[0] <= full[0] <= target <= full[1] <= short[1], (i,mask))
            check(e or full[0] == full[1], ('exact prediction', i))
            possible = abs(target) <= 10
            count = totals[e]
            count['records'] += 1
            count['actual_cheap'] += possible
            count['narrower'] += full != short
            for name, bounds in [('five',full), ('three',short), ('past',past)]:
                count[name+'_cheap'] += cheap(bounds)
                count[name+'_missed_cheap'] += possible and not cheap(bounds)
                count[name+'_false_cheap'] += cheap(bounds) and not possible
                count[name+'_outside'] += not bounds[0] <= target <= bounds[1]
            writer.writerow((i, mask, target, *full, *short, *past))
    check(len(paths)==135 and [t['records'] for t in totals]==[135,4320], 'grid')
    print(json.dumps(dict(exact=totals[0], perturbed=totals[1],
                          stability_ratios=ratios), indent=2),file=sys.stderr)


if __name__ == '__main__':
    main()
