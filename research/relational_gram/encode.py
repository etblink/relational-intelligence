"""Pair counts, the Gram matrix in pivot form, and named observations."""
import csv
from collections import Counter
from itertools import combinations, product


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def write(path, header, rows):
    with open(path, "w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(header.split())
        out.writerows(rows)


def pairs(n):
    return list(combinations(range(n), 2))


def partitions(n, s=(0,)):
    if len(s) == n:
        yield s
    else:
        for j in range(max(s)+2):
            yield from partitions(n, s+(j,))


def population(n):
    edges = pairs(n)
    triangles = [sum(1 << edges.index(e) for e in combinations(t, 2))
                 for t in combinations(range(4), 3)]
    types = [sum((p[i] == p[j]) << k for k, (i, j) in enumerate(edges))
             for p in partitions(n)]

    def passes(bits):
        return int(any(t & bits == 0 for t in triangles))

    for a, s in product(types, repeat=2):
        u, v = passes(a), passes(s)
        # One possible answer per task, and an unordered partition ID.
        yield a, s, (1, 1 << passes(a | s), 1 << (u+v), 1 << (2*u+v),
                     (min(a, s), max(a, s)))


def joined(x, y):
    if x is None:
        return y
    return (x[0]+y[0], x[1] | y[1], x[2] | y[2], x[3] | y[3],
            x[4] if x[4] == y[4] else None)


def stores(pop, mask):
    named, gram, counts = {}, {}, {}
    for a, s, t in pop:
        one, two = mask & (a ^ s), mask & a & s
        key = one, two, a & one
        named[key] = joined(named.get(key), t)
    for (one, two, a), t in named.items():
        pivot = one & -one
        row = a if a & pivot else one ^ a
        # Diagonal and pivot row restricted to singleton pairs.
        key = one, two, row
        mark = int(bool(a & pivot))
        check((row if mark else one ^ row) == a, "orientation")
        gram[key] = joined(gram.get(key), t)
    for (one, two, _), t in gram.items():
        key = one, two
        counts[key] = joined(counts.get(key), t)
    return counts, gram, named


def unresolved(t):
    return [t[j].bit_count() > 1 for j in (1, 2, 3)] + [t[4] is None]


def run():
    rows, examples = [], {}
    for n in (4, 5):
        pop = list(population(n))
        edges = len(pairs(n))
        full = (1 << edges)-1
        sums = Counter()
        for m in sorted(range(full+1), key=int.bit_count):
            d, g, named = stores(pop, m)
            size = m.bit_count()
            for name, store in zip(("counts", "gram", "named"), (d, g, named)):
                k = size, name
                sums[k, 0] += len(store)
                sums[k, 1] += len(pop)
                for t in store.values():
                    for j, b in enumerate(unresolved(t)):
                        if b:
                            sums[k, j+2] += t[0]
            for (one, two, row), t in g.items():
                base = d[one, two]
                for j in (1, 2):
                    if t[j].bit_count() == 1 and base[j].bit_count() > 1:
                        examples.setdefault((n, j), (m, one, two, row, base[j], t[j]))
        print(n, "reports", len(pop), "worlds")
        for size in range(edges+1):
            for name in ("counts", "gram", "named"):
                row = (n, size, name, *(sums[(size, name), j] for j in range(6)))
                rows.append(row)
                if size == edges:
                    print("full", *row)
            for j in (2, 3, 5):
                check(sums[(size, "gram"), j] == sums[(size, "named"), j], "swap-invariant task")
        for name in ("counts", "gram", "named"):
            print("all masks", name, *(sum(sums[(k, name), j] for k in range(edges+1))
                                       for j in range(1, 6)))
    write("coverage.csv", "n exposed store records cases joint_open count_open named_open structure_open", rows)
    write("examples.csv", "n task mask single double pivot_row count_answers gram_answers",
          ((*k, *v) for k, v in examples.items()))
    print("first gains", sorted(examples.items()))
