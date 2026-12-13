"""Search a different space of observations for a missed loss of support."""
from collections import Counter, defaultdict, namedtuple
from itertools import combinations, product
from audit import check, equal, partitions, write

Record = namedtuple("Record", "classes edges cost worlds threshold")


def pairs(n):
    return tuple(str(i)+str(j) for i, j in combinations(range(1, n+1), 2))


def profiles(n):
    names = sorted({s[:n] for s in partitions()})
    triples = {p: sum(1 << j for j, t in enumerate(combinations(range(4), 3))
                      if len({p[i] for i in t}) == 3) for p in names}
    grouped = defaultdict(list)
    for c in names:
        # One representative per equality class. One edge per required difference.
        reps = [c.index(v)+1 for v in sorted(set(c))]
        edges = [str(i)+str(j) for i, j in combinations(reps, 2)]
        same = [p for p in pairs(n) if equal(c, p)]
        eligible = [s for s in names if all(equal(s, p) for p in same)]
        for b in range(1 << len(edges)):
            needed = tuple(p for j, p in enumerate(edges) if b >> j & 1)
            feasible = tuple(s for s in eligible if all(not equal(s, p) for p in needed))
            u = min(len(set(p)) for p in feasible)
            def types(t):
                return frozenset(triples[p] for p in feasible if len(set(p)) <= t)
            grouped[types(u), types(n)].append(Record(c, needed, n-len(reps)+len(needed), feasible, u))
    return grouped


def agrees(left, right):
    # Each bit corresponds to a particular possible supporting triple.
    return all(a & b for a, b in product(left, right))


def search(n):
    groups = profiles(n)
    print(n, "reports, records per relation", sum(map(len, groups.values())), "summaries", len(groups))
    counts, winners, best = Counter(), [], 99
    for (pa, fa), (ps, fs) in product(groups, repeat=2):
        if not agrees(pa, ps):
            continue
        a = not agrees(fa, ps)
        s = not agrees(pa, fs)
        both = not agrees(fa, fs)
        label = "either" if a and s else "A" if a else "S" if s else "joint" if both else "forced"
        left, right = groups[pa, fa], groups[ps, fs]
        for i, v in Counter(r.cost for r in left).items():
            for j, w in Counter(r.cost for r in right).items():
                counts[label, i+j] += v*w
        if label == "joint":
            for l, r in product(left, right):
                cost = l.cost+r.cost
                if cost < best:
                    winners.clear()
                    best = cost
                if cost == best:
                    winners.append((l, r))
    for k in sorted({k for k, c in counts}):
        print(n, k, "number", sum(counts[t] for t in counts if t[0] == k),
              "minimum", min(c for t, c in counts if t == k))
    return counts, sorted(winners)


def run():
    records, minima = [], []
    for n in (4, 5):
        counts, winners = search(n)
        records += [(n, k, cost, v) for (k, cost), v in sorted(counts.items())]
        print(n, "smallest joint records", len(winners))
        if winners:
            print("example", winners[0])
        for a, s in winners:
            minima.append((n, a.cost+s.cost, a.classes, " ".join(a.edges), s.classes,
                           " ".join(s.edges), a.threshold, s.threshold, len(a.worlds), len(s.worlds)))
    write("approvals.csv", "reports dependence cost records", records)
    write("minimum.csv", "reports cost authors a_diff sources s_diff u v a_count s_count", minima)
