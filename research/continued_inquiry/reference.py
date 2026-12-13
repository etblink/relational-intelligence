"""Independent calculation within this study. No imports from the planner."""
from collections import Counter
from functools import lru_cache
from fractions import Fraction
from pathlib import Path
import csv

PRIOR = Path(__file__).resolve().parents[1] / "decision_inquiry"


def read(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def number(s):
    return int(s[1:], 16)


def check(test, why):
    if not test:
        raise ValueError(why)


def regular(x):
    # Direct four-by-four characterization from the previous study.
    a = len({(x >> j) & 15 for j in (0, 4, 8, 12)})
    b = len({(x >> j) & 4369 for j in range(4)})
    return min(a, b) <= 2 and max(a, b) <= 3


def partition():
    good = {x for x in range(65536) if regular(x)}
    baseline = {number(r["table"]): r for r in read(PRIOR / "cases.csv")}
    check({x for x, r in baseline.items() if r["leaf"] == "inside"} == good, "P identity")
    trials = []
    cover, invisible = set(), set()
    outcomes = Counter()
    roots = {(number(r["read"]), number(r["passed"])): r for r in read("stops.csv")}
    for row in read(PRIOR / "tree.csv"):
        if row["next_or_leaf"] not in ("inside", "outside"):
            continue
        m, a = number(row["observed"]), number(row["passes"])
        check(not m & 1 and not a & ~m, "invalid stop")
        unseen = [i for i in range(1, 16) if not m >> i & 1]
        pairs = [a+sum((j >> t & 1) << i for t, i in enumerate(unseen))
                 for j in range(1 << len(unseen))]
        full = {w+k for w in pairs for k in (0, 1)}
        check(not cover & full, "overlap")
        cover.update(full)
        if row["next_or_leaf"] == "outside":
            check(not full & good, "prior false rejection")
            continue
        r = roots.pop((m, a))
        old = full & good
        check(old and old == full & baseline.keys(), "original case keys")
        for x in old:
            check((number(baseline[x]["observed"]), number(baseline[x]["passes"])) ==
                  (m, a), "prior prefix")
        options = "".join(t for i, t in enumerate("SA") if any(x % 2 == i for x in old))
        v = tuple(int(w in old)+int(w+1 in old) for w in pairs)
        check((len(full), len(old), sum(n > 0 for n in v), options) ==
              (int(r["tables"]), int(r["P"]), int(r["visible_P"]), r["target"]), "root")
        check(all(baseline[x]["possible"] == options for x in old), "prior target")
        for w in full-old:
            label = "invisible" if w ^ 1 in good else "observable"
            if label == "invisible":
                invisible.add(w)
            outcomes[label, "all"] += 1
            outcomes[label, "wrong"] += "SA"[w % 2] not in options
        trials.append((r, v, unseen))
    check(not roots and len(cover) == 65536, "missing prefix")
    check(invisible == {w ^ 1 for w in good}-good, "wrong aliases")
    print("tables", len(cover), "P", len(good), "leaves continued", len(trials))
    print(sorted(outcomes.items()))
    return trials


@lru_cache(maxsize=6000)
def children(v):
    # The vector records multiplicities for the complete truth table of
    # observable suffixes. Each test slices alternating blocks in half.
    arms = []
    n = len(v)
    span = 1
    while span < n:
        lo, hi = [], []
        for j in range(0, n, 2*span):
            lo.extend(v[j:j+span])
            hi.extend(v[j+span:j+2*span])
        arms.append((min(span-lo.count(0), span-hi.count(0)), tuple(lo), tuple(hi)))
        span *= 2
    return tuple(arms)


def optimizer(mode, w=1, b=0, unit=1):
    # Returns discoveries, unweighted cost, cost on P, depth and initial arm.
    empty = (0, 0, 0, 0, -1)

    @lru_cache(maxsize=12000)
    def search(v):
        n, p = len(v), sum(v)
        if p == 0:
            return 2*n, 0, 0, 0, -1
        if 0 not in v:
            return empty
        arms = children(v)
        if mode in ("order", "immediate", "single", "consensus", "split"):
            j = 0
            if mode != "order":
                select = max if mode == "split" else min
                j = select(range(len(arms)), key=lambda k: arms[k][0])
            if mode in ("immediate", "single") and arms[j][0]:
                return empty
            if mode == "single" and b*n <= 2*n+(w-1)*p:
                return empty
            indices = (j,)
        else:
            indices = range(len(arms))

        best, quality = empty, (0, 0) if mode in ("price", "threshold") else None
        for j in indices:
            _, left, right = arms[j]
            l, r = search(left), search(right)
            k, q, g = l[0]+r[0], 2*n+l[1]+r[1], p+l[2]+r[2]
            weighted = q+(w-1)*g
            # At a claimed break-even point intentionally favor a positive
            # exposure count on ties to prove existence of a nonempty plan.
            score = (b*k-unit*weighted, k if mode == "threshold" else -weighted)
            if quality is None or score > quality:
                best, quality = (k, q, g, 1+max(l[3], r[3]), j), score
        return best
    return search


def run():
    trials = partition()
    efforts = {r["strategy"]: r for r in read("effort.csv")}
    totals = {name: [0]*5 for name in efforts}
    for mode in ("order", "immediate", "consensus", "split", "complete"):
        search = optimizer(mode)
        for root, v, positions in trials:
            k, q, g, worst, j = search(v)
            if mode == "complete":
                check((q, positions[j]) == (int(root["complete_cost"]), int(root["first"])),
                      "root cost or first choice")
            def add(name, hits, cost, regular_cost, depth):
                a = totals[name]
                a[0] += hits
                a[1] += hits//2 if root["target"] != "AS" else 0
                a[2] += cost
                a[3] += regular_cost
                a[4] = max(a[4], depth)
            add(mode, k, q, g, worst)
            if mode == "complete":
                add("ambiguity_only" if root["target"] == "AS" else "definite_only",
                    k, q, g, worst)
                d = len(positions)
                add("read_all", 2*v.count(0), 2*len(v)*d, sum(v)*d, d)
        search.cache_clear()
    for name, row in efforts.items():
        check(totals[name] == list(map(int, list(row.values())[1:])), name)
    print("complete policies and controls", len(efforts))

    for root, v, positions in trials:
        check(int(any(t == 0 for t, _, _ in children(v))) == int(root["immediate"]), "one step")
        ratio = Fraction(root["break_even"])
        verify = optimizer("threshold", 1, ratio.numerator, ratio.denominator)
        k, q, _, _, _ = verify(v)
        verify.cache_clear()
        check(k and Fraction(q, k) == ratio, "non-tight break-even")
    print("tight initial thresholds", len(trials))

    prices = read("prices.csv")
    for row in prices:
        w, b, mode = int(row["P_weight"]), int(row["benefit"]), row["strategy"]
        policy = optimizer("single" if mode == "single" else "price", 1 if mode == "transfer" else w, b)
        hits = cost = base = starts = 0
        for root, v, _ in trials:
            k, q, g, d, _ = policy(v)
            hits += k
            cost += q
            base += g
            starts += d > 0
            if b == 4 and w == 1 and mode == "priced":
                check((k, q) == (int(root["exposed_at_4"]), int(root["cost_at_4"])), "price four")
        policy.cache_clear()
        weighted = cost+(w-1)*base
        check([starts, hits, cost, base, weighted, b*hits-weighted] ==
              list(map(int, list(row.values())[3:])), row)
    print("weighted runs and transfer", len(prices))


if __name__ == "__main__":
    run()
