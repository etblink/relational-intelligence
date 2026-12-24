"""Exact transfer check. No model or private records."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
import json

B = (0, 1)
U = frozenset(product(B, repeat=2))


def projection(s, i):
    return {p[i] for p in s}


def relation(p):
    return p[0] ^ p[1]


def local(q, record):
    b, c, d, a = record
    return a == (c if b == q else d)


def ordinary():
    # Empty (withdrawn) and every possible single-record support at each address.
    supports = []
    for i in B:
        supports.append({U} | {frozenset(p for p in U if local(p[i], row))
                               for row in product(B, repeat=4)})
    seen = set()
    for a, b, c, d in product(*[supports[i] for i in (0, 0, 1, 1)]):
        s = a & b & c & d
        if not s:
            continue
        seen.add(s)
        assert set(product(projection(s, 0), projection(s, 1))) == s
        assert (len(set(map(relation, s))) == 1) == (len(s) == 1)
        assert projection(s, 0) == projection(a & b, 0)
        assert projection(s, 1) == projection(c & d, 1)
    assert all(len(set(map(relation, s))) == 2 for family in supports for s in family if s)
    # Deriving equality from both supports and later dropping the target input.
    target = frozenset(p for p in U if p[0] == 0)
    other = frozenset(p for p in U if p[1] == 0)
    assert set(map(relation, target & other)) == {0}
    assert projection(other, 0) == {0, 1}
    return Counter(len(s) for s in seen)


def channels():
    accepted = []
    order = sorted(U)
    for tail in product(B, repeat=3):
        table = (0,) + tail
        if not any(table):
            continue
        cells = [{p for p, answer in zip(order, table) if answer == bit} for bit in B]
        if all(projection(s, i) == set(B) and
               all(len({p[1-i] for p in s if p[i] == v}) == 1 for v in B)
               for i in B for s in cells):
            accepted.append(table)
    assert accepted == [(0, 1, 1, 0)]
    flips = Counter()
    for p, b in product(U, B):
        for error in B:
            guessed = relation(p) ^ error ^ p[1]
            read = 1 - (guessed ^ b)
            exposed = read == (p[0] ^ b)
            assert exposed == bool(error)
            flips["flipped_exposures" if error else "honest_exposures"] += int(exposed)
        assert projection({q for q in U if q[1] == p[1]}, 0) == set(B)
    return accepted, flips


@cache
def best(s, n, m, link, budget):
    # Target is context 0 by symmetry. n, m count unqueried live records.
    # Each unseen row is informative iff C != D, independently with chance 1/2.
    if len(projection(s, 0)) == 1:
        return F(1)
    if not budget:
        return F(0)

    def split(fn, left, right, available):
        total = F(0)
        for v in B:
            cell = frozenset(p for p in s if fn(p) == v)
            if cell:
                total += F(len(cell), len(s))*best(cell, left, right, available, budget-1)
        return total

    scores = [F(0)]
    for i, count in enumerate((n, m)):
        if count:
            left, right = n - (i == 0), m - (i == 1)
            miss = best(s, left, right, link, budget-1)
            hit = split(lambda p: p[i], left, right, link)
            scores.append((miss + hit)/2)
    if link:
        scores.append(split(relation, n, m, False))
    return max(scores)


def main():
    tables, failures = channels()
    result = {"supports_by_size": ordinary(), "channels": tables, "faults": failures}
    for n in (1, 2):
        rows = {}
        for k in range(6):
            plain = best(U, n, 2, False, k)
            extra = best(U, n, 2, True, k)
            # Direct fixed policy. Spend one access on the relation only if
            # that makes more distinct informative opportunities possible.
            assert plain == 1 - F(1, 2)**min(k, n)
            # The initial assertion that a fixed schedule was optimal failed.
            fixed = 1 - F(1, 2)**max(min(k, n), min(k-1, n+2))
            assert extra >= fixed
            assert extra == 1 - F(1, 2)**min(k, n+2)
            rows[k] = {"ordinary": str(plain), "link_available": str(extra), "fixed_with_link_option": str(fixed)}
        cells = [frozenset(p for p in U if relation(p) == r) for r in B]
        assert all(best(s, n, 2, False, 1) == F(1, 2) for s in cells)
        result[f"live_target_{n}"] = {"link_first_budget_2": "1/2", "optima": rows}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
