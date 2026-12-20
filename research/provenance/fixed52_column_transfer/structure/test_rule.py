"""RI-WD-16. Structural predictions versus the frozen Gram recurrence."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from hashlib import sha256
from itertools import combinations
from math import comb, factorial, prod
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from polynomial import poly, orbit  # archived comparator only


def inputs(d):
    # Stars and bars. Entry order 00, 11, 22, 01, 02, 12.
    for marks in combinations(range(d+5), 5):
        yield tuple(j-i-1 for i, j in zip((-1,)+marks, marks+(d+5,)))


def degrees(p):
    a, b, c, i, j, k = p
    return 2*a+i+j, 2*b+i+k, 2*c+j+k


def key(p):
    x, y, z = sorted(p[3:])
    if x % 2 != y % 2 or x % 2 != z % 2:
        return None
    angular = (0, y+1, z+1) if x == 1 else (x, y, z)
    return tuple(sorted(degrees(p))), angular


@cache
def radial(n, h):
    return prod(n+2*j for j in range(h))


def pairings(m):
    assert m >= 0 and m % 2 == 0
    return prod(range(1, m, 2))


@cache
def angular(n, edges):
    # Condition on two directions. Pair the i+j projections of the third.
    i, j, k = edges
    total = Fraction()
    for t in range(i % 2, min(i, j)+1, 2):
        ways = comb(i, t)*comb(j, t)*factorial(t)*pairings(i-t)*pairings(j-t)
        total += Fraction(ways*pairings(k+t), radial(n, (k+t)//2))
    return total/radial(n, (i+j)//2)


def formula(n, p, reduce=False):
    ex = degrees(p)
    if any(e % 2 for e in ex):
        return 0
    angles = key(p)[1] if reduce else p[3:]
    result = prod(radial(n, e//2) for e in ex)*angular(n, angles)
    assert result.denominator == 1
    return result.numerator


def eval_at(c, n):
    result = 0
    for v in reversed(c):
        result = result*n+v
    return result


def pairs(rows):
    counts = Counter()
    examples = {}
    for group in rows.values():
        for a, b in combinations(group, 2):
            if key(a) == key(b):
                if b in orbit(a):
                    kind = "color_permutation"
                elif sorted(a[3:]) == sorted(b[3:]):
                    kind = "angular_permutation_only"
                else:
                    kind = "unit_edge_reduction"
            elif poly(a) == poly(b):
                kind = "unexplained"
            else:
                kind = "unequal"
            counts[kind] += 1
            if kind not in examples:
                examples[kind] = (a, b)
    return dict(counts=counts, examples=examples)

def classify(positive):
    by_polynomial = defaultdict(set)
    by_key = defaultdict(set)
    by_nine = defaultdict(set)
    witness = {}
    for p in positive:
        k = key(p)
        ex = k[0]
        c = poly(p)
        by_polynomial[ex, c].add(k)
        by_key[k].add(c)
        by_nine[ex, eval_at(c, 9)].add(c)
        witness.setdefault((ex, c), p)
    split = [v for v in by_polynomial.values() if len(v) > 1]
    merged = [v for v in by_key.values() if len(v) > 1]
    coincidences = [(e, cs) for (e, _), cs in by_nine.items() if len(cs) > 1]
    return dict(positive=len(positive), keys=len(by_key), polynomials_with_powers=len(by_polynomial),
                splits=len(split), false_mergers=len(merged), n9_collisions=len(coincidences),
                first_split=sorted(split[0]) if split else None,
                first_n9=[witness[e, c] for e, cs in coincidences[:1] for c in sorted(cs)])


def main():
    groups = defaultdict(list)
    positive, baseline = [], []
    counts, out = Counter(), {}
    for d in range(19):
        for p in inputs(d):
            counts["indices"] += 1
            c = poly(p)
            if key(p) is None:
                assert not any(c)
                counts["zero"] += 1
            else:
                positive.append(p)
                if d <= 11:
                    groups[degrees(p)].append(p)
                for n in range(1, d+2):
                    v = eval_at(c, n)
                    assert formula(n, p) == formula(n, p, True) == v, (p, n)
                    counts["nonzero_checks"] += 1
            if d <= 11:
                baseline.append(p)
        if d in (11, 18):
            out[str(d)] = dict(counts=counts.copy(), **classify(positive))
    values = [[formula(n, p, True) for n in range(1, 12)] for p in sorted(baseline)]
    digest = sha256(json.dumps(values).encode()).hexdigest()
    assert digest == json.loads((ROOT/"newton.json").read_text())["table_sha256"]
    out["archive_digest"] = digest
    out["pairs_through_11"] = pairs(groups)
    assert formula(9, (0, 0, 0, 2, 0, 0)) == 9
    assert formula(9, (1, 1, 0, 0, 0, 0)) == 81
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()

