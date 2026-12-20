"""Post hoc check of the pole invariants using the largest incident powers."""
from collections import Counter
from itertools import combinations_with_replacement
from math import comb, factorial, prod
import json


def pair(m):
    assert m >= 0 and m % 2 == 0
    return prod(range(1, m, 2))


def multiply(p, root):
    return [v - root*u for v, u in zip([0]+p, p+[0])]


def divide(p, root):
    q = [0] * (len(p)-1)
    v = p[-1]
    for j in reversed(range(len(q))):
        q[j] = v
        v = p[j] + root*v
    return q, v


def test(x, y, z):
    a, b, c = (x+y)//2, (x+z)//2, (y+z)//2
    # Condition on the direction incident to y,z. Denominator D_c D_a.
    numerator = []
    for t in range(y % 2, y+1, 2):
        term = [comb(y,t)*comb(z,t)*factorial(t)*pair(y-t)*pair(z-t)*pair(x+t)]
        for r in range((x+t)//2, a):
            term = multiply(term, -2*r)
        if not numerator:
            numerator = [0]*len(term)
        for i, v in enumerate(term):
            numerator[i] += v
    assert numerator[-1] > 0
    denom = Counter(range(1, c+1)) + Counter(range(1, a+1))
    decay = sum(denom.values()) - len(numerator) + 1
    assert decay == a+(z+1)//2
    canceled = 0
    for i in sorted(denom, reverse=True):
        while denom[i]:
            q, rem = divide(numerator, 2-2*i)
            if rem:
                break
            canceled += 1
            numerator = q
            denom[i] -= 1
    last = max((i for i, d in denom.items() if d), default=0)
    double = max((i for i, d in denom.items() if d == 2), default=0)
    assert (last, double) == (b, a)
    # Multiply the reduced fraction by D_a D_b, then evaluate.
    for i, d in (Counter(range(1, a+1)) + Counter(range(1, b+1))).items():
        assert denom[i] <= d
        for _ in range(d-denom[i]):
            numerator = multiply(numerator, 2-2*i)
    top = sum(v*(2-2*b)**j for j, v in enumerate(numerator))
    h = (y-x)//2
    assert top*2**h*factorial(h) == pair(2*b)*factorial(y)
    return (last, double, decay, top), canceled


def main():
    invariants, keys = {}, {}
    counts = Counter()
    for x, y, z in combinations_with_replacement(range(49), 3):
        if x+y+z > 48 or not (x%2 == y%2 == z%2):
            continue
        data, canceled = test(x, y, z)
        key = (0, y+1, z+1) if x == 1 else (x, y, z)
        assert invariants.setdefault(data, key) == key
        assert keys.setdefault(key, data) == data
        counts["tested"] += 1
        counts["with_cancellation"] += int(canceled > 0)
        counts["without_double_pole"] += int(data[1] == 0)
        counts["unit_edge"] += int(x == 1)
        counts["highest_pole_double"] += int(data[0] == data[1] > 0)
    counts["classes"] = len(keys)
    print(json.dumps(counts, sort_keys=True, indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
