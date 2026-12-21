"""RI-LEAN-07 R3. Exact reachability and diagonal factor tests, variance one."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "provenance" /
                       "fixed52_column_transfer" / "structure"))
from test_rule import inputs, degrees, key, orbit, poly


def times(c, offset):
    """Ascending coefficients of c(n) times (n + offset)."""
    return tuple(x + offset*y for x, y in zip((0,)+c, c+(0,), strict=True))


def strip(p, stats):
    factors = Counter()
    t = list(p)
    for a in range(3):
        while t[a]:
            parent = tuple(t)
            t[a] -= 1
            child = tuple(t)
            e = degrees(child)[a]
            assert poly(parent) == times(poly(child), e)
            factors[e] += 1
            stats["stripping_steps_with_repetition"] += 1
    x, y, z = sorted(t[3:])
    bare = (0,0,0,x,y,z)
    assert poly(bare) == poly(tuple(t))
    if x == 1:
        new = (0,0,0,0,y+1,z+1)
        assert times(poly(bare), y+z) == poly(new)
        factors[y+z] -= 1
        bare = new
        stats["bare_first_power"] += 1
    a, b = poly(p), poly(bare)
    for offset, count in factors.items():
        for _ in range(abs(count)):
            if count < 0:
                a = times(a, offset)
            else:
                b = times(b, offset)
    assert a == b
    return bare, tuple(sorted((e, m) for e, m in factors.items() if m))


def targets(p):
    # In each labeling, a usable unit edge needs its opposite diagonal.
    return {(a,b,c-1,0,j+1,k+1) for a,b,c,i,j,k in orbit(p) if i == 1 and c > 0}


def main():
    vertices = [p for d in range(12) for p in inputs(d)
                if all(e % 2 == 0 for e in degrees(p))]
    assert len(vertices) == 3430
    parent = {p:p for p in vertices}

    def root(p):
        while p != parent[p]:
            parent[p] = parent[parent[p]]
            p = parent[p]
        return p

    def join(p, q):
        assert key(p) == key(q) and poly(p) == poly(q)
        parent[root(p)] = root(q)

    for p in vertices:
        for q in orbit(p):
            join(p, q)
    n_orbits = len({root(p) for p in vertices})
    assert n_orbits == len({min(orbit(p)) for p in vertices}) == 690
    for p in vertices:
        a,b,c,i,j,k = p
        if i == 1 and c:
            join(p, (a,b,c-1,0,j+1,k+1))
    groups = defaultdict(list)
    variants = defaultdict(set)
    sources = defaultdict(set)
    stats = Counter()
    witness = None
    for p in vertices:
        groups[degrees(p)].append(p)
        route = strip(p, stats)
        variants[key(p)].add(route)
        sources[route].add((key(p), poly(p)))
    for group in groups.values():
        for p, q in combinations(group, 2):
            if key(p) != key(q) or sorted(p[3:]) == sorted(q[3:]):
                continue
            odd, even = (p, q) if p[3] % 2 else (q, p)
            reachable = targets(odd)
            # An even image has exactly one zero edge, so the reverse is unique.
            assert (root(p) == root(q)) == bool(reachable & orbit(even))
            if root(p) == root(q):
                stats["connected_pairs"] += 1
            else:
                stats["disconnected_pairs"] += 1
                stats["different_even_orbit" if reachable else "no_opposite_diagonal"] += 1
                if witness is None:
                    witness = p, q
    assert stats["connected_pairs"] + stats["disconnected_pairs"] == 1464
    assert len(variants) == 415
    assert all(len(s) == 1 for s in variants.values())
    assert all(len(s) == 1 for s in sources.values())
    assert poly((0,0,0,1,1,1)) != poly((0,0,0,0,2,2))
    print(json.dumps(dict(nonzero=len(vertices), color_orbits=n_orbits,
                          literal_components=len({root(p) for p in vertices}),
                          structural_keys=len(variants), extended_routes=len(sources),
                          first_disconnected=witness, **stats), sort_keys=True, indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
