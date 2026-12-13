"""Sequentially read entries of a third, fixed project. No capability checks."""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
from families import check, core, domain, first, positions, table, write
from images import ALL, catalog

CELLS = range(9)
FULL = (1 << 512)-1


def panels():
    past, _, support = catalog()
    keys = sorted({core(table(c, 3, 3)) for c in range(512)} - past)
    masks = Counter()
    small = Counter()
    for c in range(512):
        k = core(table(c, 3, 3))
        masks[k] |= 1 << c
        if k not in past:
            small[k] += 1
    history = sum(v for k, v in masks.items() if k in past)
    origins = {k: ALL if k in past else support[k] for k in set(support) | past}
    def known(m):
        return history | sum(masks[k] for k in keys if origins[k] & m)
    results, examples = Counter(), {}
    for v in range(0, 65536, 2):
        ys = [origins.get(core(table(v+t)), 0) for t in (0, 1)]
        if not all(ys):
            continue
        for b in keys:
            match = [origins[b] & y for y in ys]
            if bool(match[0]) == bool(match[1]):
                continue
            answer = int(bool(match[1]))
            # Old answer always possible by adding one parent for C.
            # To fit the other label, B and Y must use separate parents.
            single = known(match[answer])
            opposing = known(origins[b] | ys[1-answer])
            check(single & ~opposing == 0, "single parent implies opposite remains possible")
            results[single, opposing] += small[b]
            examples.setdefault((single, opposing), (first(masks[b]), v, answer))
    return results, examples


def transformations():
    for rr, cc in product(permutations(range(3)), repeat=2):
        order = [3*i+j for i, j in product(rr, cc)]
        yield [sum((x >> i & 1) << k for k, i in enumerate(order)) for x in range(512)]


def choices():
    # Use row/column symmetry only for the inquiry on C.
    perm = list(transformations())

    @lru_cache(None)
    def canonical(m, v):
        return min((p[m], p[v]) for p in perm)

    @lru_cache(None)
    def state(m, v):
        available = [i for i in CELLS if not m >> i & 1]
        worlds = sum(1 << x for x in range(512) if x & m == v)
        children = {(canonical(m | 1 << i, v), canonical(m | 1 << i, v | 1 << i))
                    for i in available}
        return worlds, tuple(sorted(children))

    fixed = {}
    for m in range(512):
        shape = canonical(m, 0)[0]
        if shape not in fixed:
            fixed[shape] = [state(m, v)[0] for v in range(512) if not v & ~m]

    def compute(single):
        @lru_cache(None)
        def adaptive(m, v):
            worlds, children = state(m, v)
            k = 9-m.bit_count()
            if not single & worlds:
                return (1 << k,)*(k+1)
            if not worlds & ~single:
                return (0,)*(k+1)
            best = [0]*(k+1)
            for a, b in children:
                for i, (left, right) in enumerate(zip(adaptive(*a), adaptive(*b)), 1):
                    best[i] = max(best[i], left+right)
            return tuple(best)

        plans = {m: sum(s.bit_count() for s in groups if not single & s)
                 for m, groups in fixed.items()}
        row = [plans[canonical((1 << i)-1, 0)[0]] for i in range(10)]
        pre = [max(v for m, v in plans.items() if m.bit_count() == i) for i in range(10)]
        adapt = adaptive(0, 0)
        check(all(x <= y <= z for x, y, z in zip(row, pre, adapt)), "strategy order")
        check(adapt[-1] == pre[-1] == row[-1] == 512-single.bit_count(), "ceiling")
        adaptive.cache_clear()
        return row, pre, adapt

    return compute


def run():
    cases, examples = panels()
    print("initial inputs", sum(cases.values()), "distinct observation tasks", len(cases))
    check(sum(cases.values()) == 834120, "cohort")
    compute = choices()
    cache, score, detail = {}, Counter(), Counter()
    for (single, opposing), n in cases.items():
        if single not in cache:
            cache[single] = compute(single)
        row, fixed, adaptive = cache[single]
        for j in range(10):
            score[j, 0] += n*row[j]
            score[j, 1] += n*fixed[j]
            score[j, 2] += n*adaptive[j]
            score[j, 3] += n*(adaptive[j] > fixed[j])
        safe = FULL ^ opposing
        for c in positions(safe):
            for bit in CELLS:
                if safe >> (c ^ (1 << bit)) & 1:
                    detail["has_edge"] += n
        detail["settled"] += n*safe.bit_count()
        detail["inputs_can_settle"] += n*bool(safe)
        detail["inputs_can_challenge"] += n*bool(FULL ^ single)
    write("observations.csv", "budget order fixed adaptive inputs_strict_gain",
          ((j, *(score[j, k] for k in range(4))) for j in range(10)))
    print("distinct tests of H1", len(cache))
    print("full observations", sum(cases.values())*512, sorted(detail.items()))
    for tag in ("settle", "refute"):
        for (single, opposing), example in examples.items():
            ok = (FULL ^ opposing) if tag == "settle" else opposing & ~single
            if ok:
                b, y, bit = example
                print(tag, b, f"m{y:04x}", "SA"[bit], "C", first(ok))
                break
        else:
            print(tag, "none")
    check(not detail["has_edge"], "fewer than nine decisions possible")
