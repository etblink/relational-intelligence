"""Replay queries against all literal worlds and test the reported costs."""
from collections import Counter
from itertools import combinations
from enumerate_repairs import domains, read, require
from recheck import controller


def run():
    small, y = domains()
    candidates = [i for i, m in enumerate(small) if m >> 10 & 1 and y[i]]
    require(candidates == [17, 25] and small[17] == small[25], "factorization")
    print("B,Y choices", candidates, "same support", small[17].bit_count())
    allowed = [bool(small[17] >> t & 1) for t in range(512)]
    frozen = {(int(r["C"]) ^ 84) | ((int(r["D"]) ^ 239) << 9)
              for r in read("repairs.csv") if r["scope"] == "visible" and r["groups"] == "BCDY"}
    hard = {1 << i for i in [1, 2, 3, 4, 6, 8]}
    weak = [1, 32, 128]
    changes = hard | {a+b for a, b in combinations(weak, 2)}
    require(frozen == {1 << j | d << 9 for j in range(9) for d in changes}, "factor masks")
    proofs = {(int(r["mismatches"]), int(r["mask"])) for r in read("proofs.csv")}
    require(proofs == {(k, (511*k) | (511-w) << 9) for w in weak for k in (0, 1)}, "proofs")
    for row in read("paths.csv"):
        xs = row["order"].split()
        require(len(xs) == len(set(xs)) == int(row["checks"]), row)
        tests = {name: [int(p[1])*3+int(p[2]) for p in xs if p[0] == name] for name in "CD"}
        possible = []
        for name, raw in zip("CD", [84, 239]):
            possible.append(any(valid and all((((raw ^ t) >> b) & 1) ==
                                (row["mismatch"] == name+str(b//3)+str(b%3))
                                for b in tests[name]) for t, valid in enumerate(allowed)))
        require(not all(possible), "adaptive proof failed")
    print("correction masks, fixed proofs and adaptive path certificates agree")
    choose = controller()
    levels = read("effort.csv")
    for row in read("strategies.csv"):
        task, method = row["task"], row["strategy"]
        joint = task == "both"
        cost, count, worst = Counter(), Counter(), Counter()
        missed = 0
        # Reuse identical prefixes. At a leaf explicitly supply every way
        # of completing its unchecked cells and test against labelled maps.
        def visit(mask, found):
            nonlocal missed
            q, result, error, _ = choose(method, joint, mask, found)
            if q:
                require(q.bit_count() == 1 and 0 < q < 2**18 and not mask & q, "query")
                for reply in [0, q]:
                    visit(mask | q, found | reply)
                return
            fixed_survives = result and any(m & mask == found for m in frozen)
            left = (2**18-1) ^ mask
            x = left
            while True:
                flips = x | found
                truth = allowed[84 ^ (flips & 511)] and allowed[239 ^ (flips >> 9)]
                require(result == truth and error == (bool(flips) if joint else None), flips)
                missed += int(truth and not fixed_survives)
                k = flips.bit_count()
                count[k] += 1
                cost[k] += mask.bit_count()
                worst[k] = max(worst[k], mask.bit_count())
                if not x:
                    break
                x = (x-1) & left
        visit(0, 0)
        require(sum(count.values()) == 262144, "coverage")
        for r in levels:
            if r["task"] == task and r["strategy"] == method:
                k = int(r["errors"])
                require((count[k], cost[k], worst[k]) ==
                        tuple(int(r[j]) for j in ("worlds", "checks", "worst")), r)
        require((sum(cost.values()), max(worst.values()), cost[0], cost[1], worst[1]) ==
                tuple(int(row[j]) for j in ("checks", "worst", "clean", "single_total", "single_worst")), row)
        print(task, method, "all verdicts and costs agree, fits without a surviving initial mask", missed)
