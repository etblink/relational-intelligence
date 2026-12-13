"""Replay the previous stops. Score after selecting a plan per transcript."""
import csv
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
from continuation import Planner, VISIBLE

BASE = Path(__file__).resolve().parents[1] / "decision_inquiry"
MODES = ("stop", "read_all", "order", "split", "consensus", "immediate",
         "ambiguity_only", "definite_only", "complete")
WEIGHTS = (1, 16, 128)
BENEFITS = (2, 3, 4, 8, 16)


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def rows(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def write(name, fields, data):
    with open(name, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(fields.split())
        w.writerows(data)


def code(x):
    return f"m{x:04x}"


def history():
    # Generate P using only the previous ordinary decisions and the image rule.
    p = set()
    for row in rows(BASE / "archive.csv"):
        h, w, x = (int(row[k]) for k in ("rows", "columns", "pass_bits"))
        for rr in product(range(h), repeat=4):
            for cc in product(range(w), repeat=4):
                t = sum(((x >> (i*w+j)) & 1) << k
                        for k, (i, j) in enumerate(product(rr, cc)))
                p.add(t)
    return p


def replay():
    tree = {(int(r["observed"][1:], 16), int(r["passes"][1:], 16)): r["next_or_leaf"]
            for r in rows(BASE / "tree.csv")}
    stops = defaultdict(list)
    for x in range(65536):
        m = 0
        while (next_step := tree[m, x & m]).isdigit():
            b = 1 << int(next_step)
            check(b & VISIBLE and not b & m, "bad old question")
            m |= b
        if next_step == "inside":
            stops[m, x & m].append(x)
    return stops


def evaluate(planner, mode, group, free, visible):
    # Scores have no feedback path to the planner.
    result = Counter()
    for x, label, wrong in group:
        if mode == "read_all":
            hit, read = x & VISIBLE not in visible, free
        else:
            hit, read = planner.ask(lambda bit: bool(x & bit))
        check(read & ~free == 0, "re-read or hidden")
        check(not hit or label == "observable", "unsafe refutation")
        d = read.bit_count()
        result["hits"] += hit
        result["wrong_exposed"] += hit and wrong
        result["queries"] += d
        result["regular_queries"] += d if label == "P" else 0
        result["worst"] = max(result["worst"], d)
    return result


def record(total, item):
    for key, n in item.items():
        if key == "worst":
            total[key] = max(total[key], n)
        else:
            total[key] += n


def run():
    p, stops = history(), replay()
    visible = {x & VISIBLE for x in p}
    print("P tables", len(p), "visible P", len(visible), "stops", len(stops))
    counts, costs, priced = Counter(), defaultdict(Counter), defaultdict(Counter)
    events, limits, breaks = Counter(), [], Counter()
    for (m, a), tables in sorted(stops.items()):
        free = VISIBLE ^ m
        compatible = [t for t in p if t & m == a]
        targets = {t & 1 for t in compatible}
        definite = len(targets) == 1
        group = []
        for x in tables:
            label = "P" if x in p else "invisible" if (x ^ 1) in p else "observable"
            wrong = definite and (x & 1) not in targets
            group.append((x, label, wrong))
            counts[label] += 1
            counts["wrong_"+label] += wrong
        solver = Planner(free, compatible)
        root = solver.root
        check(len(tables) == root.size and root.fits, "bad prefix")
        one_step = any(not lo.fits or not hi.fits for _, lo, hi in root.choices)
        threshold = solver.threshold()
        ratio = str(Fraction(*threshold)) if threshold else "never"
        breaks[ratio] += 1
        events[one_step, "stops"] += 1
        events[one_step, "observable"] += root.size-2*root.fits
        for mode in MODES:
            policy = mode
            if mode in ("ambiguity_only", "definite_only"):
                policy = "complete" if (mode == "definite_only") == definite else "stop"
            if policy != "read_all":
                solver.plan(policy)
            outcome = evaluate(solver, mode, group, free, visible)
            if policy in ("complete", "read_all", "order", "split", "consensus"):
                check(outcome["hits"] == root.size-2*root.fits, "incomplete")
            record(costs[mode], outcome)
        check(costs["complete"]["hits"] == counts["observable"], "ceiling")
        first = root.action[0].bit_length()-1 if root.action else "-"
        complete_cost = root.cost
        for weight, benefit in product(WEIGHTS, BENEFITS):
            for mode in ("single", "priced"):
                solver.plan(mode, weight, benefit)
                result = evaluate(solver, mode, group, free, visible)
                if mode == "priced":
                    check((result["hits"], result["queries"]+(weight-1)*result["regular_queries"])
                          == (root.hits, root.cost), "score discrepancy")
                result["started"] = int(root.action is not None)
                record(priced[weight, benefit, mode], result)
                if (weight, benefit, mode) == (1, 4, "priced"):
                    events[one_step, "started4"] += result["started"]
                    events[one_step, "hits4"] += result["hits"]
                    priced4 = root.hits, root.cost
                    record(priced[128, 4, "transfer"], result)
        limits.append((code(m), code(a), root.size, len(compatible), root.fits,
                       "AS" if not definite else "SA"[min(targets)], int(one_step),
                       ratio, first, complete_cost, *priced4))

    check((counts["P"], counts["invisible"]+counts["observable"]) == (2536, 34584), counts)
    print("tables", dict(counts))
    print("immediate refutation", sorted(events.items()))
    print("thresholds", sorted(breaks.items()))
    write("stops.csv", "read passed tables P visible_P target immediate break_even first "
          "complete_cost exposed_at_4 cost_at_4", limits)
    header = "strategy exposed wrong_exposed replies replies_on_P max_replies"
    data = []
    for method in MODES:
        r = costs[method]
        data.append((method, r["hits"], r["wrong_exposed"], r["queries"],
                     r["regular_queries"], r["worst"]))
    print(header)
    for row in data:
        print(*row)
    write("effort.csv", header, data)
    data = []
    for (w, b, mode), r in sorted(priced.items()):
        cost = r["queries"] + (w-1)*r["regular_queries"]
        data.append((w, b, mode, r["started"], r["hits"], r["queries"],
                     r["regular_queries"], cost, b*r["hits"]-cost))
    write("prices.csv", "P_weight benefit strategy stops_started exposed replies "
          "replies_on_P weighted_replies net", data)
    for row in data:
        if row[1] == 4:
            print(*row)


if __name__ == "__main__":
    run()
