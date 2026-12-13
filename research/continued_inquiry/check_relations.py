"""Check relation widths by distance to a contradiction and replay via bitsets."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from reference import read, regular, check, number, PRIOR

P = {x for x in range(65536) if regular(x)}
V = sorted({x & 65534 for x in P})
ALL = (1 << len(V))-1
YES = {j: sum(1 << i for i, v in enumerate(V) if v >> j & 1) for j in range(1, 16)}
EXTRA = {number(r["table"]) for r in read(PRIOR / "cases.csv") if r["leaf"] == "outside"}


def classify(m, a):
    bitmap = ALL
    for j in YES:
        if m >> j & 1:
            bitmap &= YES[j] if a >> j & 1 else ~YES[j]
    return bitmap


def prefixes():
    return [(number(r["observed"]), number(r["passes"])) for r in read(PRIOR / "tree.csv")
            if r["next_or_leaf"] == "inside"]


def distances():
    bins, static = Counter(), Counter()
    for m, a in prefixes():
        free = tuple(j for j in YES if not m >> j & 1)
        initial = classify(m, a)

        @lru_cache(None)
        def nearest(cells, live, answers):
            if not live:
                return 0
            k = 99
            for j in cells:
                rest = tuple(i for i in cells if i != j)
                k = min(k, 1+nearest(rest, live & YES[j], answers | (1 << j)),
                        1+nearest(rest, live & ~YES[j], answers))
            bins[len(free)-len(cells), 0 if k == 99 else k] += 1
            return k

        nearest(free, initial, 0)
        nearest.cache_clear()
        # For each visible exception a witnessing subset has to intersect
        # the differences from all still viable old records.
        suffixes = [sum(1 << i for i in free if bit >> i & 1)
                    for bit in V if bit & m == a]
        masks = sorted([sum(1 << j for j in c) for n in range(len(free)+1)
                        for c in combinations(free, n)], key=int.bit_count)
        for x in set(masks)-set(suffixes):
            diffs = [x ^ v for v in suffixes]
            best = next(q for q in masks if all(q & d for d in diffs))
            static[best.bit_count()] += 2
    check(bins == {(int(r["additional_known"]), int(r["width"])): int(r["transcripts"])
                   for r in read("widths.csv")}, "widths")
    print("extensions including original stops", sum(bins.values()))
    print("fixed certificates", sorted(static.items()))
    return static


@lru_cache(maxsize=24000)
def choose(live, cells):
    # Count nonempty intersections of answer partitions. An omitted cell
    # pattern is witnessed when the number falls below two to the width.
    for k in range(1, len(cells)+1):
        best = 1 << k
        first = None
        for group in combinations(cells, k):
            parts = [live]
            for j in group:
                pos = YES[j]
                parts = [c for p in parts for c in (p & pos, p & ~pos) if c]
            if len(parts) < best:
                best, first = len(parts), group[0]
        if first is not None:
            return k, first
    raise ValueError("constant class misdetected")


def simulate(roots, mode, cap):
    result = Counter()

    def split(cells, live, worlds, d):
        if not live:
            check(not P.intersection(worlds), "false refutation")
            result["exposed"] += len(worlds)
            result["extra"] += len(EXTRA.intersection(worlds))
            return
        if live.bit_count() == 1 << len(cells):
            return
        if mode == "relations":
            width, j = choose(live, cells)
            if width > cap:
                return
        elif mode == "order":
            j = cells[0]
        else:
            def minority(i):
                return min((live & YES[i]).bit_count(), (live & ~YES[i]).bit_count())
            j = (min if mode == "consensus" else max)(cells, key=minority)
        rest = tuple(i for i in cells if i != j)
        result["total"] += len(worlds)
        result["on_p"] += len(P.intersection(worlds))
        result["max"] = max(d+1, result["max"])
        e = len(EXTRA.intersection(worlds))
        if e:
            result["extra_cost"] += e
            result["extra_max"] = max(d+1, result["extra_max"])
        yes = {w for w in worlds if w >> j & 1}
        split(rest, live & YES[j], yes, d+1)
        split(rest, live & ~YES[j], worlds-yes, d+1)

    for m, a in roots:
        free = tuple(i for i in YES if not m >> i & 1)
        worlds = {a, a | 1}
        for i in free:
            worlds |= {x | (1 << i) for x in worlds}
        split(free, classify(m, a), worlds, 0)
    return result


def run():
    static = distances()
    for row in read("relations.csv"):
        cap = 15 if row["limit"] == "all" else int(row["limit"])
        ceiling = sum(c for k, c in static.items() if k <= cap)
        r = simulate(prefixes(), "relations", cap)
        check([ceiling, r["exposed"], r["total"], r["on_p"], r["max"]] ==
              list(map(int, list(row.values())[1:])), row)
    print("conditional strategies checked", 4)
    for row in read("fresh.csv"):
        mode = row["strategy"]
        if mode in ("stop", "optimal", "prior_then_optimal"):
            continue
        cap = int(mode[9:]) if mode.startswith("relations") else 15
        r = simulate([(0, 0)], "relations" if mode.startswith("relations") else mode, cap)
        check(all(r[k] == int(v) for k, v in row.items() if k != "strategy"), row)
        print("fresh", mode, "replies", r["total"])


if __name__ == "__main__":
    run()
