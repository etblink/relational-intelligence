"""Same-author check. No imports from learner, search, or data generator."""
import csv
from collections import Counter, defaultdict
from itertools import permutations, product
from functools import lru_cache


def read(path):
    with open(path) as f:
        return list(csv.DictReader(f))


def check(ok, why):
    if not ok:
        raise ValueError(why)


def decode(s):
    return int(s[1:], 16)


def core(rows):
    rows = sorted(set(rows))
    cols = set(zip(*rows))
    return min(tuple(sorted(zip(*perm))) for perm in permutations(cols))


def panel(x, h=4, w=4):
    return tuple(tuple(x >> (w*i+j) & 1 for j in range(w)) for i in range(h))


def reconstruct():
    # A small project's images are exactly the panels whose reduced cores
    # occur among its literal nonempty subpanels after reduction.
    counts, p, extra = Counter(), set(), set()
    for x in range(65536):
        t = panel(x)
        r, c = len(set(t)), len(set(zip(*t)))
        if min(r, c) <= 2 and max(r, c) <= 3:
            p.add(x)
            counts[core(t)] += 1
        elif r == c == 3:
            a = core(t)
            if len({sum(v) for v in (*a, *zip(*a))}) == 1:
                extra.add(x)
    cases = read("cases.csv")
    check({decode(r["table"]) for r in cases if r["leaf"] == "inside"} == p, "old family")
    check({decode(r["table"]) for r in cases if r["leaf"] == "outside"} == extra, "rival")
    check(len(cases) == len(p | extra), "duplicate case")
    near = {x ^ (1 << j) for x in p for j in range(16)} - p
    check(not near & extra and len(near) == 65536-47344, "single change")
    print("reference", len(p), len(extra), "neighbors", len(near))

    seen, families = set(), {}
    for row in read("archive.csv"):
        h, w, x = (int(row[k]) for k in ("rows", "columns", "pass_bits"))
        t = panel(x, h, w)
        images = {core(tuple(tuple(v[j] for j in range(w) if cc >> j & 1)
                             for i, v in enumerate(t) if rr >> i & 1))
                  for rr in range(1, 1 << h) for cc in range(1, 1 << w)}
        seen |= images
        families[core(t)] = images
        check(sum(counts[c] for c in seen) == int(row["generated"]), "prefix")
    check(seen == counts.keys(), "archive coverage")
    removed = Counter()
    for c in families:
        kept = set().union(*(v for k, v in families.items() if k != c))
        removed[sum(counts[a] for a in seen-kept)] += 1
    print("observed classes", len(families), "losses on withholding a class", sorted(removed.items()))
    return p, extra, cases


def replay(p, extra, cases):
    # Partition whole sets of tables, including the outside stress cases.
    cases = {decode(r["table"]): r for r in cases}
    nodes = read("tree.csv")
    tree = {(decode(r["observed"]), decode(r["passes"])): r["next_or_leaf"] for r in nodes}
    check(len(tree) == len(nodes), "duplicate node")
    scores = Counter()
    depth = Counter()

    def visit(tables, tested):
        sample = next(iter(tables))
        step = tree.pop((tested, tested & sample))
        if step.isdigit():
            bit = 1 << int(step)
            check(1 < bit <= 32768 and not bit & tested, "invalid question")
            yes = {w for w in tables if w & bit}
            visit(yes, tested | bit)
            visit(tables-yes, tested | bit)
            return
        old, new = tables & p, tables & extra
        check(bool(old) != bool(new), "impure or empty leaf")
        check(step == ("inside" if old else "outside"), "wrong leaf")
        a = "".join(sorted({"SA"[x % 2] for x in old | new}))
        d = tested.bit_count()
        depth[d] += 1
        for x in tables:
            group = "P" if x in p else "extra" if x in extra else "beyond"
            if x in cases:
                r = cases[x]
                check((decode(r["observed"]), decode(r["passes"]), r["possible"]) ==
                      (tested, tested & x, a), "transcript")
            outcome = "ambiguous" if len(a) > 1 else "correct" if a == "SA"[x % 2] else "wrong"
            scores[group, step, d, outcome] += 1

    visit(set(range(65536)), 0)
    check(not tree and max(depth) == 10, "tree shape")
    check(scores == {(r["group"], r["leaf"], int(r["replies"]), r["target"]): int(r["count"])
                     for r in read("scores.csv")}, "scores")
    print("verified tables", sum(scores.values()), "leaves by depth", sorted(depth.items()))


def fixed_and_lower(p, extra):
    # One bit per possible visible record. Masking a coordinate duplicates
    # every possible record across both values of that coordinate.
    base = sum(1 << v for v in {x >> 1 for x in p})
    rivals = sum(1 << (x >> 1) for x in extra)
    check(rivals.bit_count() == len(extra), "rival projections")
    positions = range(15)
    columns = [sum(1 << x for x in range(32768) if x >> i & 1) for i in positions]
    best = [-1]*16
    best_mask = [None]*16
    individual, ordered = [0]*16, [0]*16
    finals = []
    witnesses = {x >> 1: 0 for x in extra}
    contains = [0]*15

    def visit(known, mask, start):
        k = mask.bit_count()
        hit = rivals & ~known
        individual[k] |= hit
        if hit.bit_count() > best[k] or (hit.bit_count() == best[k] and mask < best_mask[k]):
            best[k], best_mask[k] = hit.bit_count(), mask
        if mask == (1 << k)-1:
            ordered[k] = hit.bit_count()
        if k == 9:
            tag = 1 << len(finals)
            finals.append(mask)
            for j in positions:
                if mask >> j & 1:
                    contains[j] |= tag
            while hit:
                b = hit & -hit
                witnesses[b.bit_length()-1] |= tag
                hit -= b
        for i in range(start, 15):
            b = 1 << i
            relaxed = known | ((known & columns[i]) >> b) | ((known & ~columns[i]) << b)
            visit(relaxed, mask ^ b, i+1)

    visit(base, 32767, 0)
    for k, row in enumerate(read("budgets.csv")):
        check((k, ordered[k], best[k], best_mask[k]*2, individual[k].bit_count()) ==
              (int(row["replies"]), int(row["row_major"]), int(row["best_fixed"]),
               decode(row["example_mask"]), int(row["individual"])), "fixed masks")
    print("fixed masks", 2**15, "nine-cell masks", len(finals))

    # Adversary for depth nine. If one possible extra cannot be witnessed
    # by ANY final mask extending the prefix, replying as that extra wins.
    @lru_cache(maxsize=50000)
    def blocks(mask, passed):
        live = [x for x in witnesses if x & mask == passed]
        if not live or not any((x >> 1) & mask == passed for x in p):
            return False
        available = (1 << len(finals))-1
        for i in positions:
            if mask >> i & 1:
                available &= contains[i]
        if any(not witnesses[x] & available for x in live):
            return True
        if mask.bit_count() == 9:
            raise ValueError("missing terminal obstruction")
        for i in positions:
            b = 1 << i
            if mask & b:
                continue
            # All answers lie along some consistent branch, possibly different
            # for each proposed question. Try the more populated branch first.
            if any(not (witnesses[x] & available & contains[i]) for x in live):
                continue
            first = b if 2*sum(bool(x & b) for x in live) >= len(live) else 0
            if not blocks(mask | b, passed | first) and not blocks(mask | b, passed | (first ^ b)):
                return False
        return True

    check(blocks(0, 0), "nine might suffice")
    print("adversary blocks all nine-question strategies")


if __name__ == "__main__":
    p, extra, cases = reconstruct()
    replay(p, extra, cases)
    fixed_and_lower(p, extra)
