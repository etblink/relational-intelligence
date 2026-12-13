"""Verify minima by filtering labelled maps and replay the learner on them."""
from collections import Counter
from itertools import combinations, permutations, product
from audit import World, check, diagnose, write
from inquire import ask, scores
from reference import labelings, outcome, rows


def verify_search(n):
    # No quotient graph here. Intersect comparison results, merging records
    # only on identical feasible labelled maps. Count a cheapest presentation.
    labels = sorted({a[:n] for a in labelings()})
    whole = (1 << len(labels))-1
    cost = {whole: 0}
    for i, j in combinations(range(n), 2):
        same = sum(1 << k for k, x in enumerate(labels) if x[i] == x[j])
        for subset, price in list(cost.items()):
            for m in (subset & same, subset & ~same):
                if m and price+1 < cost.get(m, 99):
                    cost[m] = price+1
    bad = [sum(1 << j for j, q in enumerate(labels) if not outcome(p, q)) for p in labels]
    cells = []
    for m, price in cost.items():
        count = min(len(set(p)) for i, p in enumerate(labels) if (m >> i) & 1)
        short = fail = fail_min = 0
        for i, p in enumerate(labels):
            if (m >> i) & 1:
                fail |= bad[i]
                if len(set(p)) == count:
                    short |= 1 << i
                    fail_min |= bad[i]
        cells.append((m, short, fail, fail_min, price))
    stats = Counter()
    for _, _, fail, fail_min, p in cells:
        for m, short, _, _, q in cells:
            if fail_min & short:
                continue
            a, s = fail & short, fail_min & m
            k = "either" if a and s else "A" if a else "S" if s else "joint" if fail & m else "forced"
            stats[k, p+q] += 1
    expected = {(r["dependence"], int(r["cost"])): int(r["records"])
                for r in rows("approvals.csv") if int(r["reports"]) == n}
    check(stats == expected, "search counts")
    print(n, "reports, checked", len(cells)**2, "pairs of records")


def orbit(a, s):
    def rename(edges, perm):
        return " ".join(sorted("".join(sorted(perm[int(k)-1] for k in e)) for e in edges.split()))
    return {(rename(x, p+"5"), rename(y, p+"5"))
            for t in permutations("1234") for p in ["".join(t)] for x, y in [(a, s), (s, a)]}


def run():
    verify_search(4)
    verify_search(5)
    minima = rows("minimum.csv")
    check(orbit(minima[0]["a_diff"], minima[0]["s_diff"]) ==
          {(r["a_diff"], r["s_diff"]) for r in minima}, "one orbit")
    labels = labelings()
    pairs = ["".join(p) for p in combinations("12345", 2)]
    def same(p, e):
        return p[int(e[0])-1] == p[int(e[1])-1]
    def pool(row, role):
        ds = row[role.lower()+"_diff"].split()
        return [p for p in labels if all(not same(p, e) for e in ds)], [role+e for e in pairs if e not in ds]

    details, totals, traces = [], Counter(), []
    for index, row in enumerate(minima):
        check(row["authors"] == row["sources"] == "01234" and row["u"] == row["v"] == "3", row)
        left, a = pool(row, "A")
        right, s = pool(row, "S")
        failures = [(p, q) for p, q in product(left, right) if not outcome(p, q)]
        check(len(failures) == 1, "unique reversal")
        p, q = failures[0]
        critical = {t for t in a+s if same(p if t[0] == "A" else q, t[1:])}
        check(len(critical) == 2, "two equalities")
        for banned in [(), *product(a, s)]:
            menu = [e for e in a+s if e not in banned]
            kind = "full" if not banned else "blocked" if critical.intersection(banned) else "available"
            group = []
            for u, v in product(left, right):
                replies = sum(1 << j for j, e in enumerate(menu) if same(u if e[0] == "A" else v, e[1:]))
                removed = int(len(set(u)) > 3) + 2*int(len(set(v)) > 3)
                group.append(World(u, v, removed, outcome(u, v), replies))
            x, rivals = diagnose(group)
            check(x == 1 and set(rivals) == {3}, "joint dependence")
            check(rivals[3][:2] == (p, q), "witness")
            for method, (coverage, cost, tree) in scores(group).items():
                if method not in ("adaptive", "fixed", "all"):
                    continue
                corrected = settled = used = 0
                for w in group:
                    answer, log, peers = ask(group, tree, lambda j: w.replies >> j & 1)
                    require = {z.answer for z in group if all(z.replies >> j & 1 == b for j, b in log)}
                    check(all(j < len(menu) for j, _ in log) and
                          answer == (w.answer if len(require) == 1 else "?"), "reply")
                    used += len(log)
                    settled += int(answer != "?")
                    corrected += int(answer == 0)
                    if index == 0 and method == "adaptive" and not w.answer:
                        traces.append((" ".join(banned) or "-", kind, p, q,
                                       " ".join(menu[j]+"="+str(b) for j, b in log), len(peers), answer))
                check((settled, used) == (coverage, cost), method)
                check(corrected == int(kind != "blocked"), "can correct")
                for k, v in enumerate((1, len(group), coverage, corrected, cost)):
                    totals[kind, method, k] += v
            if not banned:
                details.append((index, p, q, " ".join(sorted(critical)), len(group)))
    write("wrong_approvals.csv", "index author source matches worlds", details)
    write("reverse_trace.csv", "protected kind author source comparisons left answer", traces)
    output = [(k, m, *(totals[k, m, j] for j in range(5)))
              for k, m in sorted({key[:2] for key in totals})]
    write("recovery.csv", "menu method records worlds settled corrected checks", output)
    for r in output:
        print(*r)
