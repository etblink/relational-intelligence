"""Exact reweighting of the same 80 physical settings per observed panel."""
from collections import Counter
from decide import solve, start, schedule, evaluate, shape, UNIFORM
from reference import canonical, optimum, read
from panels import check, panels, opposites, write, code

CLEAN = (1, 1, True)
TESTS = (UNIFORM, (36, 135, False), (36, 1485, False),
         (396, 135, False), (396, 1485, False))


def replay(diff, path):
    # Counts by clean / copy only / convention only / both.
    cost = [0]*4
    for row in range(5):
        for col in range(16):
            seen = set()

            def ask(j):
                check(j and j not in seen, "bad recheck")
                seen.add(j)
                return row == -j if j < 0 else col == j

            found = evaluate(path, diff, ask, lambda r: ask(-r))
            check(found == (diff[row] >> col & 1), "decision")
            cost[2*bool(row)+bool(col)] += len(seen)
    return cost


def score(totals, r, t):
    clean, copy, convention, both = totals
    return clean*r*t+copy*r+convention*t+both


def run(batch):
    # Bound each invocation. Batch zero freezes the costs of both portable
    # policies. Later batches reuse those four totals per representative.
    check(batch in (0, 1, 2), "batch")
    pinned = {item["representative"]: item for item in read("shapes.csv")}
    examples = {}
    for y, matrix in panels():
        key = code(y)
        if key in pinned:
            diff = opposites(matrix)
            cols = tuple(tuple(line >> j & 1 for line in diff) for j in range(16))
            examples[key] = diff, shape(diff), canonical(cols)
    check(len(examples) == len(pinned) == 701, "missing shapes")
    results, costs = [], {}
    if batch:
        stationary = read("portable.csv")
        for strategy, tag in ((CLEAN, "clean"), (UNIFORM, "original")):
            costs[strategy] = {r["panel"]: [int(r[f"{tag}_{i}"]) for i in range(4)]
                               for r in stationary}
        results = [tuple(r.values()) for r in read("sensitivity.csv")]
        check(len(results) == 2*batch-1, "run batches in order")
    for weights in ((CLEAN, UNIFORM), TESTS[1:3], TESTS[3:])[batch]:
        r, t, prioritize_clean = weights
        mass = (4+r)*(15+t)
        verify, first = {}, Counter()
        higher = clean_total = new = original = safe = 0
        costs[weights] = {}
        worst = (-1,)
        for key, (diff, matrix, kind) in examples.items():
            n = int(pinned[key]["panels"])
            full, depth, _, _ = solve(5, *matrix, weights)
            action = start(*matrix, weights)
            if kind not in verify:
                verify[kind] = optimum(kind, *weights)
            check(verify[kind] == (full, depth, action), (weights, key))
            path = schedule(diff, weights)
            observed = replay(diff, path)
            costs[weights][key] = observed
            check(full == score(observed, r, t) and depth == observed[0], "reweighting")
            minimum = int(pinned[key]["clean_minimum"])
            if prioritize_clean:
                check(depth == minimum, "clean guarantee")
                continue
            first[action] += n
            higher += n*(depth > minimum)
            clean_total += n*depth
            transfer = score(costs[UNIFORM][key], r, t)
            clean_first = score(costs[CLEAN][key], r, t)
            check(full <= min(transfer, clean_first), "worse than a fixed strategy")
            new += n*full
            original += n*transfer
            safe += n*clean_first
            worst = max(worst, (transfer-full, key, transfer, full, depth))
        solve.cache_clear()
        if prioritize_clean:
            continue
        results.append((r, t, mass*32768, new, original, safe, clean_total, higher,
                        first["copy"], first["code"], first["either"], first["stop"], *worst))
        print("weights", r, t, "tuned, uniform, clean-first",
              *(round(x/(32768*mass), 6) for x in (new, original, safe)),
              "extra on clean", higher, "max loss", worst[1], round(worst[0]/mass, 6))
    if not batch:
        write("portable.csv", "panel clean_0 clean_1 clean_2 clean_3 "
              "original_0 original_1 original_2 original_3",
              ((k, *costs[CLEAN][k], *costs[UNIFORM][k]) for k in examples))
    write("sensitivity.csv", "code_default copy_default mass tuned uniform clean_first clean_checks "
          "above_clean_minimum copy_start code_start either_start stop max_loss example "
          "old_cost tuned_cost tuned_clean", results)


if __name__ == "__main__":
    import sys
    run(int(sys.argv[1]))
