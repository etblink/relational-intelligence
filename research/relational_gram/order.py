"""Test complete and partial equality panels, and construct parity witnesses."""
from itertools import combinations, combinations_with_replacement, product
from math import comb
from encode import check, pairs, partitions, write


def profile(p):
    return sum((p[i] == p[j]) << k for k, (i,j) in enumerate(pairs(len(p))))


def atom(x, width):
    # Base 8 digits for the upper triangle including diagonal. Four terms
    # per sum at most. Exact integer addition cannot carry between digits.
    digits = combinations_with_replacement(range(width), 2)
    return sum((x >> i & x >> j & 1) << (3*k) for k,(i,j) in enumerate(digits))


def search(n, mask):
    width = len(pairs(n))
    types = sorted({profile(p) & mask for p in partitions(n)})
    pieces = [atom(t, width) for t in types]
    seen = {}
    example = None
    for t in combinations_with_replacement(range(len(types)), 4):
        a,b,c,d = t
        value = pieces[a]+pieces[b]+pieces[c]+pieces[d]
        if value in seen:
            if example is None:
                example = [tuple(types[j] for j in z) for z in (seen[value], t)]
        else:
            seen[value] = t
    nsets = comb(len(types)+3,4)
    return (n, mask, mask.bit_count(), len(types), nsets, len(seen), nsets-len(seen)), example


def parity(k, side):
    # k+1 independent equality questions on disjoint report pairs.
    for row in product((0,1), repeat=k+1):
        if sum(row) % 2 == side:
            p = []
            for j, equal in enumerate(row):
                p.extend((2*j, 2*j+1-equal))
            yield tuple(p)


def run():
    records, collisions = [], []
    for n in range(2,6):
        full = (1 << len(pairs(n)))-1
        masks = range(full+1) if n <= 4 else (full,)
        for m in sorted(masks,key=int.bit_count):
            row, example = search(n, m)
            records.append(row)
            if example:
                collisions.append((n, m, *(" ".join(map(str,t)) for t in example)))
            if m == full:
                print("complete", *row)
    print("partial masks with collisions", len(collisions))
    print("first example", collisions[:1])
    write("panels.csv", "reports mask visible profiles assignments gram_keys excess", records)
    write("collisions.csv", "reports mask first second", collisions)

    results, examples = [], []
    for k in range(1,6):
        n = 2*(k+1)
        a,b = [list(parity(k, s)) for s in (0,1)]
        edges = pairs(n)
        active = [edges.index((i,i+1)) for i in range(0,n,2)]
        panels = [list(map(profile, group)) for group in (a,b)]
        for group in panels:
            check(all(x & ~sum(1<<j for j in active) == 0 for x in group), "cross pairs")
        for j in range(1,k+2):
            for selection in combinations(active,j):
                m = sum(1<<i for i in selection)
                x,y = [sum(p & m == m for p in group) for group in panels]
                check((x == y) == (j <= k), "parity")
        counts = [sum(len(set(p)) >= k+2 for p in w) for w in (a,b)]
        check(abs(counts[0]-counts[1]) == 1, "standalone decision")
        results.append((len(a), n, k, x, y, *counts))
        if k == 2:
            for side, columns in zip(("even","odd"),(a,b)):
                for j, c in enumerate(columns):
                    examples.append((side, j, " ".join(str(q+1) for q in c), len(set(c))))
    print("types, reports, matched order, next counts, passing types", results)
    write("parity.csv", "types reports equal_through even_next odd_next even_pass odd_pass", results)
    write("six_reports.csv", "panel type identities distinct", examples)
