"""Same-author check by direct maps. No imports from either experiment module."""
import csv
from functools import lru_cache
from itertools import combinations, permutations, product
from pathlib import Path


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def read(name):
    with Path(name).open() as file:
        return list(csv.DictReader(file))


def lengths(p):
    return len(p), len(p[0])


def area(p):
    h, w = lengths(p)
    return h*w


def select(p, rows, cols):
    return tuple("".join(p[i][j] for j in cols) for i in rows)


def by_hand(p):
    # Remove identical rows and columns, sort rows for each column order.
    r = tuple(dict.fromkeys(p))
    c = tuple(dict.fromkeys(zip(*r)))
    return min(tuple(sorted("".join(s) for s in zip(*t))) for t in permutations(c))


def subsets(n):
    return [x for k in range(1, n+1) for x in combinations(range(n), k)]


def small():
    reps, total = set(), 0
    for h, w in product(range(1, 5), repeat=2):
        if h*w > 9:
            continue
        for word in product("AS", repeat=h*w):
            reps.add(by_hand(tuple("".join(word[i:i+w]) for i in range(0, h*w, w))))
            total += 1
    check((total, len(reps)) == (1226, 27), "quotient")
    return {p: {by_hand(select(p, rows, cols))
                for rows in subsets(len(p)) for cols in subsets(len(p[0]))} for p in reps}


@lru_cache(None)
def generate(p):
    h, w = lengths(p)
    return {sum((x == "A") << k for k, x in enumerate("".join(select(p, rr, cc))))
            for rr in product(range(h), repeat=4) for cc in product(range(w), repeat=4)}


@lru_cache(None)
def reject(p):
    # Irreducible representatives have distinct rows and distinct columns.
    # They must occur at distinct indices even if repetition is permitted.
    h, w = lengths(p)
    ans = set()
    for rr in permutations(range(4), h):
        for cc in permutations(range(4), w):
            fixed = {4*i+j: p[a][b] for a, i in enumerate(rr) for b, j in enumerate(cc)}
            ones = sum(1 << k for k in fixed if fixed[k] == "A")
            free = 65535 ^ sum(1 << k for k in fixed)
            mask = free
            while True:
                ans.add(ones | mask)
                if mask == 0:
                    break
                mask = (mask-1) & free
    return ans


def name(w):
    return f"m{w:04x}"


def examples(policy, limit, down, records, queries):
    eligible = {p for p in down if area(p) <= limit}
    # The direct canonical representative has no duplicate profiles.
    good = {p for p in eligible if (max(lengths(p)) <= 2 or
            (policy == "expanded" and min(lengths(p)) <= 2 and max(lengths(p)) == 3))}
    bad = eligible-good
    yes = {p for p in good if all(p not in down[q] for q in good-{p})}
    no = {p for p in bad if down[p] & bad == {p}}
    expected = {("/".join(p), str(int(p in good))) for p in yes | no}
    for data, exact in ((records, True), (queries, False)):
        rows = [(r["panel"], r["permitted"]) for r in data
                if r["policy"] == policy and int(r["area"]) == limit]
        check(len(rows) == len(set(rows)) and expected <= set(rows), "necessary examples")
        if exact:
            check(expected == set(rows), "boundary")
        seen = set()
        for panel, reply in rows:
            p = tuple(panel.split("/"))
            check(p in eligible-seen and (p in good) == (reply == "1"), panel)
            seen |= down[p] if p in good else {q for q in eligible if p in down[q]}
        check(seen == eligible, "incomplete")
    return yes, no


def geometry(policy, no, valid, writer):
    # The only incorrect completions that could change a definite decision.
    wrong = {w ^ 1 for w in valid if (w ^ 1) not in valid}
    order = sorted(no, key=lambda p: (area(p), len(p), p))
    codes = [0]*65536
    for i, p in enumerate(order):
        for w in reject(p):
            codes[w] |= 1 << i
    supports = {codes[w] for w in wrong}
    check(0 not in supports, "uncovered rival")
    masks = [s for s in range(1 << len(order)) if all(s & x for x in supports)]
    cost = min(s.bit_count() for s in masks)
    best = [s for s in masks if s.bit_count() == cost]
    print(policy, "exclusions", len(order), "definite", len(wrong), "minimum", cost,
          "minimum sets", len(best), "sufficient sets", len(masks))
    for i, p in enumerate(order):
        only = {w for w, v in enumerate(codes) if v == 1 << i}
        lost = only & wrong
        check(only, "no private witness")
        writer.writerow((policy, "/".join(p), len(reject(p)), len(only), name(min(only)),
                         len(wrong & reject(p)), len(lost), name(min(lost) ^ 1) if lost else "",
                         sum(bool(s & (1 << i)) for s in best)))
    for s in best:
        # Admit everything except the sources of retained exclusions.
        wider = {w for w, v in enumerate(codes) if not (s & v)}
        check(valid <= wider and not wider & wrong, "false cover")
        added = wider-valid
        check(all((w ^ 1) not in valid for w in added), "changed old prediction")
        print("omit", ["/".join(p) for i, p in enumerate(order) if not s & (1 << i)],
              "extra tables", len(added), "first", name(min(added)) if added else "-",
              "extra visible records", len({w & 65534 for w in added}))


def run():
    old = {int(r["visible_mask"][1:], 16) + (choice[0] == "A")
           for r in read("../structure_discovery/observations.csv") if r["errors"] == "0"
           for choice in r["joint_options"].split("|")}
    novel = {int(r["table"][1:], 16) for r in read("../explanation_repair/splits.csv")}
    down = small()
    curves, records, queries, predictions = map(read, ("curve.csv", "certificates.csv",
                                                       "queries.csv", "predictions.csv"))
    with open("deletions.csv", "w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(("policy", "exclusion", "rejected", "private", "example_private",
                         "rivals", "lost_decisions", "example_true", "minimum_sets_using"))
        for policy, valid in (("original", old), ("expanded", old | novel)):
            for limit in range(1, 10):
                yes, no = examples(policy, limit, down, records, queries)
                pos = set().union(*(generate(p) for p in yes))
                neg = set().union(*(reject(p) for p in no))
                row, = [r for r in curves if r["policy"] == policy and int(r["area"]) == limit]
                check(pos <= valid and not neg & valid, "bad sign")
                check((len(pos), len(neg)) == (int(row["accepted"]), int(row["rejected"])), row)
                for group, test in (("old", old), ("novel", novel)):
                    true = sum(w not in neg and (w ^ 1) in neg for w in test)
                    false = sum(w in neg and (w ^ 1) not in neg for w in test)
                    neither = sum(w in neg and (w ^ 1) in neg for w in test)
                    results = (true, false, len(test)-true-false-neither, neither)
                    check(results == tuple(int(row[group+"_"+k]) for k in
                                            ("right", "wrong", "uncertain", "blocked")), row)
            check(pos == valid and len(pos)+len(neg) == 65536, "cover")
            wanted = {name(w & 65534): "AS" if (w ^ 1) in valid else "SA"[w & 1] for w in valid}
            actual = {r["visible"]: r["possible"] for r in predictions if r["policy"] == policy}
            check(wanted == actual, "predictions")
            # No training panel contains four rows AND four columns.
            check(all(min(lengths(p)) < 4 for p in down), "large training example")
            # With only positive evidence the universal policy is consistent.
            universal = set(range(65536))
            check(pos <= universal, "universal policy")
            forced = sum((w ^ 1) not in universal for w in valid)
            print(policy, "direct images", len(pos), "literal rejections", len(neg),
                  "positive-only forced answers", forced)
            geometry(policy, no, valid, writer)


if __name__ == "__main__":
    run()
