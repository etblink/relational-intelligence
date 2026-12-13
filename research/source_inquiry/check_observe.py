"""Literal partial labelled tables. Recheck capability and observation limits."""
from collections import Counter
from functools import lru_cache
from itertools import product
from audit import data, inputs, read, require, join, Q


def optimal(allowed):
    # A state is a ternary string: 0, 1 or unobserved. No symmetry reduction.
    fixed = Counter()
    @lru_cache(None)
    def f(known, ones):
        if known == 511:
            return (int(not (allowed >> ones & 1)),)
        missing = 511 ^ known
        best = [0]*(missing.bit_count()+1)
        while missing:
            k = missing & -missing
            missing ^= k
            a = f(known+k, ones)
            b = f(known+k, ones+k)
            for d, (x, y) in enumerate(zip(a, b), 1):
                best[d] = max(best[d], x+y)
        # Even if every further completion is a conflict, it can be
        # detected now only if both branches are entirely outside H1.
        if best[1] == 1 << (9-known.bit_count()):
            best[0] = best[1]
        return tuple(best)

    result = f(0, 0)
    for m in range(512):
        v = m
        while True:
            fixed[m] += f(m, v)[0]
            if not v:
                break
            v = (v-1) & m
    row = [fixed[(1 << d)-1] for d in range(10)]
    pre = [max(v for m, v in fixed.items() if m.bit_count()==d) for d in range(10)]
    f.cache_clear()
    return row, pre, result


def observations(variants, cases):
    history = ((1 << 512)-1) ^ join(variants)
    def available(profiles):
        flags = join(profiles)
        return history | join(variants[i] for i in Q if flags >> i & 1)
    totals, tasks = Counter(), Counter()
    for (one, old, other), n in cases.items():
        single = available(one)
        tasks[single] += n
        require(available(old).bit_count() == 512, "old outcome missing")
        alternate = available(other)
        totals["settled"] += n*(512-alternate.bit_count())
        totals["can_settle"] += n*(alternate.bit_count() < 512)
        totals["can_challenge"] += n*(single.bit_count() < 512)
        diff = alternate ^ ((1 << 512)-1)
        for i in range(9):
            # Every eight-entry projection still permits the opposite answer.
            minus = sum(1 << v for v in range(512) if not (v >> i & 1))
            require(not diff & minus & (diff >> (1 << i)), "short decision")
    for m, n in tasks.items():
        row, fixed, adaptive = optimal(m)
        for j in range(10):
            for k, v in enumerate((row[j], fixed[j], adaptive[j], int(adaptive[j] > fixed[j]))):
                totals[j, k] += v*n
    for j, row in enumerate(read("observations.csv")):
        require([totals[j, k] for k in range(4)] == list(map(int, list(row.values())[1:])), j)
    print("all budgets agree", totals["can_challenge"], totals["can_settle"], totals["settled"], flush=True)


def reversal(variants, cases):
    # Enumerate partial labelled projects via projections of each class,
    # keeping only those whose completions are all outside the archive.
    labels = [next((1 << i for i in Q if variants[i] >> y & 1), 4096)
              for y in range(512)]
    costs = {}
    for cells in product((0, 1, 2), repeat=9):
        sub = sum((x == 1) << j for j, x in enumerate(cells))
        missing = sum((x == 2) << j for j, x in enumerate(cells))
        value, t = 0, missing
        while True:
            value |= labels[sub+t]
            if value & 4096 or not t:
                break
            t = (t-1) & missing
        if value < 4096:
            costs[value] = min(costs.get(value, 10), 9-missing.bit_count())
    print("constraint costs", sorted(Counter(costs.values()).items()))
    # Propagate supports from supersets of positive evidence to subsets.
    @lru_cache(None)
    def covered(profiles):
        out = set()
        for p in profiles:
            q = p
            while True:
                out.add(q)
                if q == 0:
                    break
                q = (q-1) & p
        return out
    totals = Counter()
    for (_, old, other), n in cases.items():
        sizes = covered(other) - covered(old)
        size = min((p.bit_count() for p in sizes), default=-1)
        if size == 2:
            # A short proof would have a pair of compatible full patterns
            # among its completions. Test all conditions intersecting them.
            best = 19
            for a, ca in costs.items():
                first = {p for p in old if p & a}
                right = {p for p in other if p & a}
                occupied = join(first)
                for b, cb in costs.items():
                    if not occupied & b and any(p & b for p in right):
                        best = min(best, ca+cb)
            require(best == 18, "two-project cost")
        totals[size] += n
    require(totals == {int(v["minimum_projects"]):int(v["inputs"]) for v in read("reversal.csv")},
            sorted(totals.items()))
    print("complete and partial reversal counts agree", sorted(totals.items()))


def run():
    variants, small, large = data()
    cases = inputs(variants, small, large)
    observations(variants, cases)
    reversal(variants, cases)
