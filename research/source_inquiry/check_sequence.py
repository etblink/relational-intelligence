"""Verify the two-report task by direct parent maps and a second cost recursion."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement
from audit import require, read, parents, maps, bits, ARCHIVE, join
from sequence import plan


def truth():
    records = [bits(int(r["pass_bits"]), int(r["rows"]), int(r["columns"])) for r in read(ARCHIVE)]
    past = [join(maps(t, n) for t in records) for n in (3, 4)]
    providers = []
    for t in parents():
        small = maps(t, 3) | past[0]
        large = maps(t, 4) | past[1]
        providers.append((small, (large >> 0x12de) & 3))
    possible = [set(), set(), set()]
    for i, j in combinations_with_replacement(range(160), 2):
        both = providers[i][0] | providers[j][0]
        if not both >> 10 & 1:
            continue
        labels = providers[i][1] | providers[j][1]
        for a in (0, 1):
            if labels >> a & 1:
                possible[a].add(both)
        if i == j and labels:
            possible[2].add(both)
    # For every C, get the D values able to coexist with C for each status.
    rows = []
    for c in range(512):
        allowed = [join(m for m in pool if m >> c & 1) for pool in possible]
        rows.append(bytes(sum(((m >> d) & 1) << k for k, m in enumerate(allowed))
                          for d in range(512)))
    return rows


def costs(rows):
    # Group complete projects only by the output as a function of the other
    # complete project. Work backwards to merge partial projects having the
    # same unordered set of attainable pairs of child states.
    reps = [rows.index(row) for row in sorted(set(rows))]
    transitions, leaves, weight, classes = [], [], [], {}
    distributions = {}
    for m in reversed(range(512)):
        missing = [1 << i for i in range(9) if not m >> i & 1]
        hist = Counter()
        for v in range(512):
            if v & ~m:
                continue
            if not missing:
                name = reps.index(rows.index(rows[v]))
                edges, types = (), 1 << name
            else:
                edges = tuple(sorted({tuple(sorted((classes[m+k,v], classes[m+k,v+k]))) for k in missing}))
                left, right = edges[0]
                types = leaves[left] | leaves[right]
                name = ("moves", edges)
            if name not in classes:
                classes[name] = len(transitions)
                transitions.append(edges)
                leaves.append(types)
                weight.append(1 << len(missing))
            idx = classes[m, v] = classes[name]
            hist[types] += 1
        distributions[m] = tuple(sorted(hist.items()))

    @lru_cache(None)
    def settled(a, b):
        values = {rows[x][y] for i, x in enumerate(reps) if a >> i & 1
                  for j, y in enumerate(reps) if b >> j & 1}
        return len(values) == 1

    @lru_cache(None)
    def optimum(i, j):
        if settled(leaves[i], leaves[j]):
            return 0
        return weight[i]*weight[j] + min(
            [optimum(a, j)+optimum(b, j) for a, b in transitions[i]] +
            [optimum(i, a)+optimum(i, b) for a, b in transitions[j]])

    @lru_cache(None)
    def waiting(x, y):
        return sum(a*b for u, a in x for v, b in y if not settled(u, v))

    # Every labelled set of positions is a possible fixed prefix.
    best = [0]*(1 << 18)
    for m in reversed(range((1 << 18)-1)):
        n = waiting(distributions[m & 511], distributions[m >> 9])
        best[m] = (n << (18-m.bit_count())) + min(
            best[m | (1 << k)] for k in range(18) if not m >> k & 1)
    start = classes[0, 0]
    result = {"fixed": best[0], "adaptive": optimum(start, start)}
    print("distinct outcome rows", len(reps), "states", len(transitions), "optimal totals", result, flush=True)
    optimum.cache_clear()
    return result


def run():
    rows = truth()
    opt = costs(rows)
    end, choose, _, costs_from_plan, _ = plan()
    require(opt == costs_from_plan, "optimum")
    expected = {(r["strategy"], int(r["reads"]), int(r["status"])): int(r["pairs"])
                for r in read("depths.csv")}
    for method in ("row", "fixed", "adaptive"):
        @lru_cache(None)
        def action(m, v):
            s = end(m, v)
            if s is not None:
                return -1, s
            return choose((m, v), method), None

        counts = Counter()
        for x in range(1 << 18):
            m = v = 0
            while True:
                q, answer = action(m, v)
                if q < 0:
                    break
                require(0 <= q < 18 and not (m >> q & 1), "forbidden or repeated query")
                m |= 1 << q
                v |= x & (1 << q)
            require(answer == rows[x & 511][x >> 9], "missed outcome")
            counts[method, m.bit_count(), answer] += 1
        require(counts == {k: v for k, v in expected.items() if k[0] == method}, "histogram")
        action.cache_clear()
        print(method, sum(counts.values()), "pairs match", flush=True)
