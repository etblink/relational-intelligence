"""Independent scoring route. Generate targets by labelled selections and test every tree."""
import sys
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
from functools import lru_cache

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "linked_projects"))
from reference import read, parents, bits, maps, join, ARCHIVE

Q = range(12)
PAIRS = list(combinations(Q, 2))


def require(value, message):
    if not value:
        raise ValueError(message)


def data():
    keys = read(ROOT / "linked_projects" / "patterns.csv")
    codes = [int(t["code"]) for t in keys]
    require([t["pattern"] for t in keys] == [t["pattern"] for t in read("questions.csv")], "order")
    old = [bits(int(r["pass_bits"]), int(r["rows"]), int(r["columns"])) for r in read(ARCHIVE)]
    p3, p4 = [join(maps(t, n) for t in old) for n in (3, 4)]
    variants = [maps(bits(t, 3, 3), 3) & ~p3 for t in codes]
    require(join(variants).bit_count() + p3.bit_count() == 512 and
            sum(v.bit_count() for v in variants) == join(variants).bit_count(), "classes")
    small, large = [], []
    for t in parents():
        m = maps(t, 3)
        small.append(sum(1 << i for i, b in enumerate(codes) if m >> b & 1))
        large.append(maps(t, 4) | p4)
    require([sum(p >> i & 1 for p in small) for i in Q] ==
            [int(t["single_yes"]) for t in read("questions.csv")], "small profiles")
    return variants, small, large


def inputs(variants, small, large):
    # Work from every labelled completion back to its possible providers.
    rows = defaultdict(int)
    for p, xs in zip(small, large):
        rows[p] |= xs
    supports = [0]*65536
    profiles = list(rows)
    for i, p in enumerate(profiles):
        for j, byte in enumerate(rows[p].to_bytes(8192, "little")):
            for k in range(8):
                if byte >> k & 1:
                    supports[8*j+k] |= 1 << i
    targets = Counter(zip(supports[::2], supports[1::2]))
    sets = {m: frozenset(p for i, p in enumerate(profiles) if m >> i & 1) for m in set(supports)}
    broaden = {m: {p | q for p in vals for q in profiles} for m, vals in sets.items()}
    cases = Counter()
    for i, variants_i in enumerate(variants):
        def compatible(values):
            return frozenset(p for p in values if p >> i & 1)
        for (a, b), n in targets.items():
            if not a or not b:
                continue
            u, v = compatible(sets[a]), compatible(sets[b])
            if bool(u) == bool(v):
                continue
            old, rev = (a, b) if u else (b, a)
            cases[u | v, compatible(broaden[old]), compatible(broaden[rev])] += n*variants_i.bit_count()
    return cases


def tally(results, key, value, n):
    for j, v in enumerate(value):
        results[key, j] += n*v


def find_best(trials):
    # Exhaustively score each legal policy. Entries ordered by ID break ties.
    high_c, high_d = (-1, -1), (-1, -1)
    for p, d, value in trials:
        if (p, d) > high_c:
            high_c, c = (p, d), value
        if (d, p) > high_d:
            high_d, a = (d, p), value
    return c, a


def report(groups):
    count = [0]*5
    for size, flags in groups:
        if not size:
            continue
        # bit 0 = H1 possible, bit 1 = old answer, bit 2 = opposite
        col = {3: 0, 7: 1, 2: 2, 4: 3, 6: 4}[flags]
        count[col] += size
    return (sum(count[2:]), count[0]+count[2]+count[3], *count)


def trials(rows):
    for row in rows:
        yield row[0], row[1], row


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def run():
    variants, small, large = data()
    cases = inputs(variants, small, large)
    print("visible inputs", sum(cases.values()), "classes", len(cases), flush=True)
    totals, disputes, gain, limits = Counter(), Counter(), Counter(), Counter()
    for (h, o, r), n in cases.items():
        universe = o | r
        states = {p: (p in h) + 2*(p in o) + 4*(p in r) for p in universe}
        for mode in ("none", "positive", "all"):
            for p, flag in states.items():
                if mode == "none":
                    flag = 7
                if mode == "positive":
                    for q, value in states.items():
                        if p & q == p:
                            flag |= value
                require(flag & states[p] == states[p], "lost a compatible parent")
                limits[mode, "fits" if flag & 1 else "refuted", flag >> 1] += n
        partitions = [[[0, 0] for _ in range(4)] for _ in PAIRS]
        for p, bits_used in states.items():
            replies = [(p >> j) & 1 for j in Q]
            for bins, (a, b) in zip(partitions, PAIRS):
                g = bins[2*replies[a]+replies[b]]
                g[0] += 1
                g[1] |= bits_used
        singles = []
        for i in Q:
            bins = [[0, 0], [0, 0]]
            for p, value in states.items():
                g = bins[p >> i & 1]
                g[0] += 1
                g[1] |= value
            singles.append(report(bins))
        fixed, branches = [], {}
        for (a, b), bins in zip(PAIRS, partitions):
            fixed.append(report(bins))
            branches[a, b] = report(bins[:2]), report(bins[2:])
            branches[b, a] = report(bins[::2]), report(bins[1::2])
        adaptive = (add(branches[i, j][0], branches[i, k][1])
                    for i, j, k in product(Q, repeat=3) if j != i and k != i)
        tally(totals, "order", fixed[0], n)
        for label, options in (("1", singles), ("fixed", fixed), ("adaptive", adaptive)):
            c, d = find_best(trials(options))
            tally(totals, "challenge_"+label, c, n)
            tally(totals, "decide_"+label, d, n)
            disputes[label] += n*(c[:2] != d[:2])
            if label == "fixed":
                c0, d0 = c[0], d[1]
            elif label == "adaptive":
                gain["challenge"] += n*(c[0] > c0)
                gain["decide"] += n*(d[1] > d0)
    for row in read("scores.csv"):
        require([totals[row["method"], k] for k in range(7)] ==
                list(map(int, list(row.values())[1:])), row)
    for row in read("limits.csv"):
        require([limits[row["access"], row["one_source"], k] for k in (1, 2, 3)] ==
                list(map(int, list(row.values())[2:])), row)
    print("all policy and information-limit columns agree")
    print("no common optimum", sorted(disputes.items()))
    print("strict gain from adapting", sorted(gain.items()))
