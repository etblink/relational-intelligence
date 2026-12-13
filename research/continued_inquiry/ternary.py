"""Full cross-check of the global minimum. No relabeling or planner imports."""
from array import array
from reference import regular, read, check, number


def run():
    # 0 and 1 are revealed values, 2 is an unanswered position.
    # Each ternary index accounts for every extension of one partial record.
    stride = [3**i for i in range(15)]
    index = [0]
    for step in stride:
        index += [x+step for x in index]
    cost = array("i", [0])*(3**15)
    for x in range(65536):
        if regular(x):
            cost[index[x >> 1]] = -1
    full = 32767
    for missing in range(1, full+1):
        price = 1 << missing.bit_count()
        base = 2*index[missing]
        jumps = [s for i, s in enumerate(stride) if missing >> i & 1]
        first = jumps.pop()
        fixed = full ^ missing
        a = fixed
        while True:
            pos = base+index[a]
            x = cost[pos-first]
            y = cost[pos-first-first]
            if x == y and x <= 0:
                cost[pos] = x
            else:
                best = (x if x > 0 else 0)+(y if y > 0 else 0)
                for jump in jumps:
                    x = cost[pos-jump]
                    y = cost[pos-jump-jump]
                    total = (x if x > 0 else 0)+(y if y > 0 else 0)
                    if total < best:
                        best = total
                cost[pos] = price+best
            if not a:
                break
            a = (a-1) & fixed
    print("unreduced ternary states", len(cost), "minimum replies", 2*cost[-1])
    rows = read("stops.csv")
    for r in rows:
        m = number(r["read"]) >> 1
        a = number(r["passed"]) >> 1
        check(2*cost[2*index[full ^ m]+index[a]] == int(r["complete_cost"]), "suffix")
    print("inherited optima verified", len(rows))
    best, = [r for r in read("fresh.csv") if r["strategy"] == "optimal"]
    check(2*cost[-1] == int(best["total"]), "global minimum")


if __name__ == "__main__":
    run()
