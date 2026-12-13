"""Minimax depth to recover an invariant when only counts were retained."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from encode import check, pairs, population, stores, write

TASKS = ("gram", "joint", "count")


def bits(x):
    while x:
        yield x & -x
        x &= x-1


@lru_cache(16000)
def solve(cols, labels):
    # One bit per possible orientation. A cut and its complement are equivalent.
    all_rows = (1 << len(labels))-1
    groups = defaultdict(int)
    for j, t in enumerate(labels):
        groups[t] |= 1 << j

    @lru_cache(None)
    def depth(m):
        i = (m & -m).bit_length()-1
        if not m & ~groups[labels[i]]:
            return 0
        best = 99
        for q in cols:
            a = m & q
            if a and a != m:
                best = min(best, 1+max(depth(a), depth(m ^ a)))
                if best == 1:
                    break
        return best

    result = depth(all_rows)
    depth.cache_clear()
    check(result != 99, "unobservable")
    return result


def cuts(v, n):
    return tuple(sorted({min(q, ((1 << n)-1) ^ q) for q in v} - {0}))


def costs(one, states):
    if len(states) == 1:
        return [(0, 0)]*3
    # Use one representative per global swap for relative queries and
    # include both orientations when named comparisons are available.
    n = len(states)
    fields = [sum(int(bool(z & b)) << i for i, (z, t) in enumerate(states)) for b in bits(one)]
    rel = cuts((a ^ b for a, b in combinations(fields, 2)), n)
    named = cuts((a | ((((1 << n)-1) ^ a) << n) for a in fields), 2*n)
    result = []
    for labels in (tuple(range(n)), *(tuple(t[j] for z,t in states) for j in (1,2))):
        r, k = solve(rel, labels), solve(named, labels+labels)
        check((r == k == 0) or r+1 <= k <= 2*r, "comparison bound")
        result.append((r,k))
    return result


def run():
    totals, examples = Counter(), {}
    for n in (4,5):
        pop = list(population(n))
        full = (1 << len(pairs(n)))-1
        for mask in range(full+1):
            d, g, _ = stores(pop, mask)
            cells = defaultdict(list)
            for (one, two, row), t in g.items():
                cells[one, two].append((row, t))
            for (one, two), states in cells.items():
                for task, (r, k) in zip(TASKS, costs(one, states)):
                    key = n, int(mask == full), task, r, k
                    totals[key,0] += 1
                    totals[key,1] += d[one, two][0]
                    examples.setdefault(key, (mask, one, two, len(states)))
        print(n, "reports", solve.cache_info())
    rows = [(*p, totals[p,0], totals[p,1], *v) for p,v in sorted(examples.items())]
    write("cost.csv", "n full task relative named records cases mask single double alternatives", rows)
    for r in rows:
        if r[0] == 5:
            print(*r[:7])
