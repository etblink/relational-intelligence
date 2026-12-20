"""Exploratory check with the column count as an indeterminate."""
from hashlib import sha256
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
import json
from pathlib import Path
import sys
from check import EDGES, orbit, powers, rebuild, determinant
from fractions import Fraction


@cache
def poly(p):
    # Coefficients in ascending order for E[G^p] with variance-one entries.
    if sum(p) == 0:
        return (1,)
    slot = next(i for i, v in enumerate(p) if v)
    i, j = EDGES[slot]
    rem = list(p)
    rem[slot] -= 1
    out = [0] * (sum(p) + 1)
    if i == j:
        out[1:] = poly(tuple(rem))
    for k, mult in enumerate(rem):
        if mult == 0:
            continue
        a, b = EDGES[k]
        for u, v in ((a, b), (b, a)):  # diagonals contribute twice
            if i != u:
                continue
            child = rem.copy()
            child[k] -= 1
            child[EDGES.index(tuple(sorted((j, v))))] += 1
            for degree, coef in enumerate(poly(tuple(child))):
                out[degree] += mult * coef
    return tuple(out)


def value(p, n):
    return sum(c*n**k for k, c in enumerate(poly(p)))


def main(folder):
    layers, domain = rebuild(folder, set())
    groups = defaultdict(list)
    for p in domain:
        for n, table in enumerate(layers, start=1):
            assert value(p, n) == table.get(p, 0)
        if layers[0].get(p):
            groups[powers(p)].append(p)
    counts, degrees = Counter(), defaultdict(Counter)
    examples = {}
    for rows in groups.values():
        for a, b in combinations(rows, 2):
            identical = poly(a) == poly(b)
            assert identical == all(value(a, n) == value(b, n) for n in range(sum(a)+1))
            if b in orbit(a):
                assert identical
                key = "permutation"
            elif identical:
                key = "other_identity"
            elif value(a, 9) == value(b, 9):
                key = "nine_only_test_collision"
            else:
                key = "unequal_at_nine"
            if key not in examples:
                examples[key] = [[p, poly(p)] for p in (a, b)]
            counts[key] += 1
            degrees[sum(a)][key] += 1
    assert poly((0, 0, 0, 2, 0, 0)) == (0, 1, 0)
    assert poly((1, 1, 0, 0, 0, 0)) == (0, 0, 1)
    values = [[value(p, n) for n in range(1, 12)] for p in sorted(domain)]
    digest = sha256(json.dumps(values).encode()).hexdigest()
    # Post hoc. Select a representative by polynomial and sorted powers.
    # Store labeled exponents separately, and check against the MGF routine.
    canonical = {}
    routes = {}
    for p in sorted(domain):
        ex = powers(p)
        if any(k % 2 for k in ex):
            continue
        key = (tuple(sorted(ex)), poly(p))
        rep = canonical.setdefault(key, p)
        routes[p] = rep, tuple(k//2 for k in ex)
    mgf = determinant(folder, domain)
    reps = {p: Fraction(value(p, 9), 2**sum(p)) for p in canonical.values()}
    for p in domain:
        result = (None, Fraction(0))
        if p in routes:
            r, labels = routes[p]
            result = labels, reps[r]
        assert result == mgf[p]
    orbits = len({min(orbit(p)) for p in routes})
    print(json.dumps(dict(reconstructed=len(domain), permutation_classes=orbits, canonical_classes=len(canonical), table_sha256=digest, checks=len(domain)*len(layers), counts=counts,
                          by_degree=degrees, examples=examples), sort_keys=True, indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main(Path(sys.argv[1]))

